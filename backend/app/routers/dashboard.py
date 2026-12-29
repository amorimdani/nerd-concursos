"""Dashboard analytics endpoint."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload
from app.database import get_db
from app.models import Topic, StudyResource, QuestionAttempt, Question, SimuladoSession
from app.routers.questions import get_latest_attempts_map
from app.schemas import DashboardOut

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("", response_model=DashboardOut)
def get_dashboard(db: Session = Depends(get_db)):
    """Return aggregated study progress and question accuracy metrics."""
    total_topics = db.query(Topic).count()
    completed_topics = db.query(Topic).filter(Topic.completed.is_(True)).count()
    total_resources = db.query(StudyResource).count()
    completed_resources = db.query(StudyResource).filter(StudyResource.completed.is_(True)).count()

    attempts = db.query(QuestionAttempt).all()
    total_attempts = len(attempts)
    correct_attempts = sum(1 for a in attempts if a.is_correct)
    accuracy_percent = round((correct_attempts / total_attempts) * 100, 1) if total_attempts else 0.0
    simulados_completed = db.query(SimuladoSession).filter(SimuladoSession.completed.is_(True)).count()

    latest_attempts = get_latest_attempts_map(db)
    wrong_question_count = sum(1 for ok in latest_attempts.values() if not ok)

    q_map = {
        q.id: q
        for q in db.query(Question).options(joinedload(Question.subject)).all()
    }

    banca_agg: dict[str, dict[str, int]] = {}
    subj_agg: dict[str, dict[str, int]] = {}
    for a in attempts:
        q = q_map.get(a.question_id)
        if not q:
            continue
        banca_agg.setdefault(q.banca, {"total": 0, "correct": 0})
        banca_agg[q.banca]["total"] += 1
        if a.is_correct:
            banca_agg[q.banca]["correct"] += 1

        sname = q.subject.name if q.subject else "Geral"
        subj_agg.setdefault(sname, {"total": 0, "correct": 0})
        subj_agg[sname]["total"] += 1
        if a.is_correct:
            subj_agg[sname]["correct"] += 1

    banca_stats = [
        {
            "banca": b,
            "total": v["total"],
            "correct": v["correct"],
            "percent": round((v["correct"] / v["total"]) * 100, 1),
        }
        for b, v in banca_agg.items()
    ]
    subject_stats = [
        {
            "subject": s,
            "total": v["total"],
            "correct": v["correct"],
            "percent": round((v["correct"] / v["total"]) * 100, 1),
        }
        for s, v in subj_agg.items()
    ]

    return DashboardOut(
        total_topics=total_topics,
        completed_topics=completed_topics,
        total_resources=total_resources,
        completed_resources=completed_resources,
        total_attempts=total_attempts,
        correct_attempts=correct_attempts,
        wrong_question_count=wrong_question_count,
        accuracy_percent=accuracy_percent,
        simulados_completed=simulados_completed,
        banca_stats=banca_stats,
        subject_stats=subject_stats,
    )
