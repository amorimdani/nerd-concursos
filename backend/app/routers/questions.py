"""Practice questions endpoints with filtering and instant feedback."""

import math
import re
import unicodedata
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from app.database import get_db
from app.models import Question, QuestionAttempt, Topic
from app.schemas import QuestionOut, PaginatedQuestionsOut, AnswerSubmitIn, AnswerResultOut

router = APIRouter(prefix="/api/questions", tags=["questions"])

_STOPWORDS = {
    "para", "como", "sobre", "entre", "com", "dos", "das", "nos", "nas",
    "uma", "uns", "umas", "pelo", "pela", "pelos", "pelas", "que", "por",
    "seu", "sua", "seus", "suas", "geral", "nocoes", "conceitos", "basicos",
    "principios", "aplicacoes", "analise", "gestao", "sistema", "sistemas",
}


def _norm(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def _keywords(text: str) -> list[str]:
    words = re.findall(r"[a-z0-9]{4,}", _norm(text))
    return [w for w in words if w not in _STOPWORDS]


def filter_questions_by_topic(
    pool: list[Question],
    topic_id: int | None,
    subtopic: str | None,
    db: Session,
    fallback: bool = False,
) -> list[Question]:
    """Filter questions matching a child topic or subtopic."""
    if not topic_id and not subtopic:
        return pool

    kws: list[str] = []
    if topic_id:
        topic = db.query(Topic).filter(Topic.id == topic_id).first()
        if topic:
            kws.extend(_keywords(topic.title))
    if subtopic:
        kws = _keywords(subtopic) + kws

    def _matches(q: Question) -> bool:
        if topic_id and q.topic_id == topic_id and not subtopic:
            return True
        haystack = _norm(f"{q.topic_tag} {q.statement} {q.explanation} {q.fgv_tip}")
        if subtopic:
            sub_kws = _keywords(subtopic)
            return bool(sub_kws and any(k in haystack for k in sub_kws))
        return any(k in haystack for k in kws)

    matched = [q for q in pool if _matches(q)]
    if matched:
        return matched
    return pool if fallback else []


def get_latest_attempts_map(db: Session) -> dict[int, bool]:
    """Return mapping of question_id -> is_correct for each question's most recent attempt."""
    attempts = (
        db.query(QuestionAttempt)
        .order_by(QuestionAttempt.created_at.asc(), QuestionAttempt.id.asc())
        .all()
    )
    latest: dict[int, bool] = {}
    for a in attempts:
        latest[a.question_id] = bool(a.is_correct)
    return latest


def filter_questions_by_status_and_search(
    pool: list[Question],
    status: str | None,
    search: str | None,
    db: Session,
) -> list[Question]:
    """Filter questions by attempt status ('wrong' | 'unanswered') and text search."""
    result = pool
    if status in {"wrong", "unanswered"}:
        latest = get_latest_attempts_map(db)
        if status == "wrong":
            result = [q for q in result if q.id in latest and not latest[q.id]]
        else:
            result = [q for q in result if q.id not in latest]

    if search and search.strip():
        needle = _norm(search.strip())
        result = [
            q
            for q in result
            if needle in _norm(f"{q.statement} {q.topic_tag} {q.orgao} {q.subject.name if q.subject else ''}")
        ]
    return result


def to_question_out(q: Question) -> QuestionOut:
    """Serialize Question ORM object without leaking correct_key."""
    return QuestionOut(
        id=q.id,
        subject_id=q.subject_id,
        subject_name=q.subject.name if q.subject else "",
        topic_id=q.topic_id,
        topic_tag=q.topic_tag or "",
        banca=q.banca,
        orgao=q.orgao,
        year=q.year,
        cargo=q.cargo,
        difficulty=q.difficulty,
        is_real=bool(q.is_real),
        statement=q.statement,
        options=q.options,
    )


def _filtered_query(
    db: Session,
    banca: str | None = None,
    subject_id: int | None = None,
    difficulty: str | None = None,
    is_real: bool | None = None,
):
    query = db.query(Question).options(joinedload(Question.subject))
    if banca and banca != "Todas":
        query = query.filter(Question.banca == banca)
    if subject_id:
        query = query.filter(Question.subject_id == subject_id)
    if difficulty and difficulty != "Todas":
        query = query.filter(Question.difficulty == difficulty)
    if is_real is not None:
        query = query.filter(Question.is_real == is_real)
    return query


@router.get("", response_model=list[QuestionOut])
def list_questions(
    banca: str | None = None,
    subject_id: int | None = None,
    topic_id: int | None = None,
    subtopic: str | None = None,
    difficulty: str | None = None,
    is_real: bool | None = None,
    status: str | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
):
    """List questions filtered by banca, subject, topic/subtopic, difficulty, origin, status, or text search."""
    questions = _filtered_query(db, banca, subject_id, difficulty, is_real).order_by(Question.id).all()
    questions = filter_questions_by_topic(questions, topic_id, subtopic, db, fallback=False)
    questions = filter_questions_by_status_and_search(questions, status, search, db)
    return [to_question_out(q) for q in questions]


@router.get("/paged", response_model=PaginatedQuestionsOut)
def list_questions_paged(
    banca: str | None = None,
    subject_id: int | None = None,
    topic_id: int | None = None,
    subtopic: str | None = None,
    difficulty: str | None = None,
    is_real: bool | None = None,
    status: str | None = None,
    search: str | None = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db),
):
    """Paginated list of questions with total count and page metadata."""
    query = _filtered_query(db, banca, subject_id, difficulty, is_real).order_by(Question.id)
    if topic_id or subtopic or (status in {"wrong", "unanswered"}) or (search and search.strip()):
        pool = filter_questions_by_topic(query.all(), topic_id, subtopic, db, fallback=False)
        pool = filter_questions_by_status_and_search(pool, status, search, db)
        total = len(pool)
        total_pages = max(1, math.ceil(total / page_size))
        safe_page = min(page, total_pages)
        offset = (safe_page - 1) * page_size
        questions = pool[offset : offset + page_size]
    else:
        total = query.count()
        total_pages = max(1, math.ceil(total / page_size))
        safe_page = min(page, total_pages)
        offset = (safe_page - 1) * page_size
        questions = query.offset(offset).limit(page_size).all()
    return PaginatedQuestionsOut(
        items=[to_question_out(q) for q in questions],
        total=total,
        page=safe_page,
        page_size=page_size,
        total_pages=total_pages,
    )


@router.post("/{question_id}/answer", response_model=AnswerResultOut)
def submit_answer(question_id: int, payload: AnswerSubmitIn, db: Session = Depends(get_db)):
    """Evaluate answer, persist attempt, and return gabarito comentado + FGV tip."""
    q = db.query(Question).filter(Question.id == question_id).first()
    if not q:
        raise HTTPException(status_code=404, detail="Questão não encontrada")

    selected = payload.selected_key.strip().upper()
    is_correct = selected == q.correct_key.upper()

    db.add(QuestionAttempt(question_id=q.id, selected_key=selected, is_correct=is_correct))
    db.commit()

    return AnswerResultOut(
        question_id=q.id,
        selected_key=selected,
        correct_key=q.correct_key,
        is_correct=is_correct,
        explanation=q.explanation,
        fgv_tip=q.fgv_tip,
    )
