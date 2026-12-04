"""Mock exam (simulado) creation, submission, scoring, and history."""

import random
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from app.database import get_db
from app.models import Question, QuestionAttempt, SimuladoSession, Subject
from app.routers.questions import filter_questions_by_topic, to_question_out
from app.schemas import (
    SimuladoCreateIn,
    SimuladoOut,
    SimuladoSubmitIn,
    SimuladoResultOut,
    SimuladoReviewItem,
    SubjectBreakdown,
)

router = APIRouter(prefix="/api/simulados", tags=["simulados"])


@router.get("", response_model=list[SimuladoOut])
def list_simulados(db: Session = Depends(get_db)):
    """List past simulado sessions."""
    sessions = db.query(SimuladoSession).order_by(SimuladoSession.created_at.desc()).limit(20).all()
    return [
        SimuladoOut(
            id=s.id,
            title=s.title,
            banca_filter=s.banca_filter,
            total_questions=s.total_questions,
            correct_count=s.correct_count,
            score_percent=s.score_percent,
            duration_seconds=s.duration_seconds,
            completed=s.completed,
            created_at=s.created_at,
            questions=[],
        )
        for s in sessions
    ]


@router.post("", response_model=SimuladoOut)
def create_simulado(payload: SimuladoCreateIn, db: Session = Depends(get_db)):
    """Create a new timed simulado session from filtered questions."""
    query = db.query(Question).options(joinedload(Question.subject))
    if payload.banca and payload.banca != "Todas":
        query = query.filter(Question.banca == payload.banca)
    if payload.subject_id:
        query = query.filter(Question.subject_id == payload.subject_id)
    if payload.category and payload.category != "Todas":
        query = query.join(Subject).filter(Subject.category == payload.category)
    if payload.is_real is not None:
        query = query.filter(Question.is_real == payload.is_real)

    pool = filter_questions_by_topic(query.all(), payload.topic_id, payload.subtopic, db, fallback=False)
    if not pool:
        raise HTTPException(status_code=400, detail="Nenhuma questão encontrada para os filtros selecionados")

    sample_size = min(max(payload.count, 1), len(pool))
    selected = random.sample(pool, sample_size)

    session = SimuladoSession(
        title=payload.title,
        banca_filter=payload.banca or "Todas",
        total_questions=sample_size,
        question_ids=[q.id for q in selected],
    )
    db.add(session)
    db.commit()
    db.refresh(session)

    return SimuladoOut(
        id=session.id,
        title=session.title,
        banca_filter=session.banca_filter,
        total_questions=session.total_questions,
        correct_count=session.correct_count,
        score_percent=session.score_percent,
        duration_seconds=session.duration_seconds,
        completed=session.completed,
        created_at=session.created_at,
        questions=[to_question_out(q) for q in selected],
    )


@router.post("/{simulado_id}/submit", response_model=SimuladoResultOut)
def submit_simulado(simulado_id: int, payload: SimuladoSubmitIn, db: Session = Depends(get_db)):
    """Grade a simulado, record attempts, and return detailed subject breakdown."""
    session = db.query(SimuladoSession).filter(SimuladoSession.id == simulado_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Simulado não encontrado")

    questions = (
        db.query(Question)
        .options(joinedload(Question.subject))
        .filter(Question.id.in_(session.question_ids))
        .all()
    )
    q_map = {q.id: q for q in questions}

    correct_count = 0
    review: list[SimuladoReviewItem] = []
    by_subject: dict[str, dict[str, int]] = {}

    for qid in session.question_ids:
        q = q_map.get(qid)
        if not q:
            continue
        selected = payload.answers.get(str(qid))
        selected_norm = selected.strip().upper() if selected else None
        is_correct = selected_norm == q.correct_key.upper()
        if is_correct:
            correct_count += 1

        subj_name = q.subject.name if q.subject else "Geral"
        by_subject.setdefault(subj_name, {"total": 0, "correct": 0})
        by_subject[subj_name]["total"] += 1
        if is_correct:
            by_subject[subj_name]["correct"] += 1

        if selected_norm:
            db.add(
                QuestionAttempt(
                    question_id=q.id,
                    selected_key=selected_norm,
                    is_correct=is_correct,
                    simulado_id=session.id,
                )
            )

        review.append(
            SimuladoReviewItem(
                question_id=q.id,
                subject_name=subj_name,
                topic_tag=q.topic_tag or "",
                banca=q.banca,
                orgao=q.orgao,
                year=q.year,
                cargo=q.cargo,
                is_real=bool(q.is_real),
                statement=q.statement,
                options=q.options,
                selected_key=selected_norm,
                correct_key=q.correct_key,
                is_correct=is_correct,
                explanation=q.explanation,
                fgv_tip=q.fgv_tip,
            )
        )

    total = len(review)
    score_percent = round((correct_count / total) * 100, 1) if total else 0.0

    session.correct_count = correct_count
    session.score_percent = score_percent
    session.duration_seconds = payload.duration_seconds
    session.answers = payload.answers
    session.completed = True
    db.commit()

    breakdown = [
        SubjectBreakdown(
            subject_name=name,
            total=vals["total"],
            correct=vals["correct"],
            percent=round((vals["correct"] / vals["total"]) * 100, 1) if vals["total"] else 0.0,
        )
        for name, vals in by_subject.items()
    ]

    return SimuladoResultOut(
        id=session.id,
        title=session.title,
        total_questions=total,
        correct_count=correct_count,
        score_percent=score_percent,
        duration_seconds=payload.duration_seconds,
        breakdown=breakdown,
        review=review,
    )
