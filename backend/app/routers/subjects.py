"""Subjects, ordered topics playlist, and public study resources endpoints."""

from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from app.database import get_db
from app.models import Subject, Topic, StudyResource, Question
from app.schemas import SubjectSummaryOut, SubjectDetailOut, TopicOut, TopicSummaryOut, ResourceOut
from app.subtopic_links import build_subtopic_links_map, get_links_for_item

router = APIRouter(prefix="/api/subjects", tags=["subjects"])


def _to_summary(subj: Subject, q_count: int) -> SubjectSummaryOut:
    return SubjectSummaryOut(
        id=subj.id,
        slug=subj.slug,
        name=subj.name,
        category=subj.category,
        cargo_focus=subj.cargo_focus,
        weight_priority=subj.weight_priority,
        order_index=subj.order_index,
        description=subj.description,
        fgv_notes=subj.fgv_notes,
        total_topics=len(subj.topics),
        completed_topics=sum(1 for t in subj.topics if t.completed),
        total_resources=len(subj.resources),
        completed_resources=sum(1 for r in subj.resources if r.completed),
        question_count=q_count,
        topics=[TopicSummaryOut.model_validate(t) for t in subj.topics],
    )


@router.get("", response_model=list[SubjectSummaryOut])
def list_subjects(cargo_focus: str | None = None, db: Session = Depends(get_db)):
    """List all subjects ordered by study priority, optionally filtered by cargo focus."""
    query = db.query(Subject).options(joinedload(Subject.topics), joinedload(Subject.resources))
    if cargo_focus and cargo_focus != "Todos":
        query = query.filter(Subject.cargo_focus.in_([cargo_focus, "Ambos"]))
    subjects = query.order_by(Subject.order_index).all()

    q_counts = {
        s.id: db.query(Question).filter(Question.subject_id == s.id).count()
        for s in subjects
    }
    return [_to_summary(s, q_counts[s.id]) for s in subjects]


@router.get("/search")
def search_topics(q: str, db: Session = Depends(get_db)):
    """Search across all subjects, topics, and subtopics (e.g. GraphQL, Scrum, Pix)."""
    term = q.strip().lower()
    if len(term) < 2:
        return []

    subjects = db.query(Subject).options(joinedload(Subject.topics)).order_by(Subject.order_index).all()
    matches = []
    for s in subjects:
        for t in s.topics:
            subs = t.subtopics or []
            if term in t.title.lower() or any(term in sub.lower() for sub in subs) or term in s.name.lower():
                matches.append(
                    {
                        "subject_slug": s.slug,
                        "subject_name": s.name,
                        "topic_id": t.id,
                        "topic_title": t.title,
                        "matching_subtopics": [sub for sub in subs if term in sub.lower()],
                    }
                )
    return matches[:30]


def _to_topic_out(topic: Topic, subj: Subject) -> TopicOut:
    subs = topic.subtopics or []
    return TopicOut(
        id=topic.id,
        subject_id=topic.subject_id,
        title=topic.title,
        subtopics=subs,
        source_tag=topic.source_tag,
        order_index=topic.order_index,
        completed=topic.completed,
        topic_links=get_links_for_item(subj.slug, subj.name, topic.title),
        subtopic_links=build_subtopic_links_map(subj.slug, subj.name, topic.title, subs),
    )


@router.get("/{slug}", response_model=SubjectDetailOut)
def get_subject(slug: str, db: Session = Depends(get_db)):
    """Get subject details with ordered topics and public study playlist."""
    subj = (
        db.query(Subject)
        .options(joinedload(Subject.topics), joinedload(Subject.resources))
        .filter(Subject.slug == slug)
        .first()
    )
    if not subj:
        raise HTTPException(status_code=404, detail="Matéria não encontrada")

    q_count = db.query(Question).filter(Question.subject_id == subj.id).count()
    summary = _to_summary(subj, q_count)
    return SubjectDetailOut(
        **summary.model_dump(exclude={"topics"}),
        topics=[_to_topic_out(t, subj) for t in subj.topics],
        resources=[ResourceOut.model_validate(r) for r in subj.resources],
    )


@router.patch("/topics/{topic_id}/toggle", response_model=TopicOut)
def toggle_topic(topic_id: int, db: Session = Depends(get_db)):
    """Toggle completion status of an ordered study topic."""
    topic = db.query(Topic).options(joinedload(Topic.subject)).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Tópico não encontrado")
    topic.completed = not topic.completed
    topic.completed_at = datetime.now(timezone.utc) if topic.completed else None
    db.commit()
    db.refresh(topic)
    return _to_topic_out(topic, topic.subject)


@router.patch("/resources/{resource_id}/toggle", response_model=ResourceOut)
def toggle_resource(resource_id: int, db: Session = Depends(get_db)):
    """Toggle completion status of a public study resource."""
    res = db.query(StudyResource).filter(StudyResource.id == resource_id).first()
    if not res:
        raise HTTPException(status_code=404, detail="Recurso não encontrado")
    res.completed = not res.completed
    db.commit()
    db.refresh(res)
    return ResourceOut.model_validate(res)
