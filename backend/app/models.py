"""SQLAlchemy ORM models for BACEN Auditor study platform."""

from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


def utcnow() -> datetime:
    """Return current UTC timestamp."""
    return datetime.now(timezone.utc)


class Subject(Base):
    """Exam subject (e.g., Engenharia de Software, Língua Portuguesa)."""

    __tablename__ = "subjects"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(200))
    category: Mapped[str] = mapped_column(String(80))  # Basicos, Especificos TI, Auditoria/Economia
    cargo_focus: Mapped[str] = mapped_column(String(80))  # Auditor TI, Auditor Geral, Ambos
    weight_priority: Mapped[int] = mapped_column(Integer, default=1)  # 1=Normal, 2=Alta, 3=Critica
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    description: Mapped[str] = mapped_column(Text, default="")
    fgv_notes: Mapped[str] = mapped_column(Text, default="")

    topics: Mapped[list["Topic"]] = relationship(
        back_populates="subject", cascade="all, delete-orphan", order_by="Topic.order_index"
    )
    resources: Mapped[list["StudyResource"]] = relationship(
        back_populates="subject", cascade="all, delete-orphan", order_by="StudyResource.order_index"
    )
    questions: Mapped[list["Question"]] = relationship(back_populates="subject")


class Topic(Base):
    """Ordered curriculum topic within a subject."""

    __tablename__ = "topics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(400))
    subtopics: Mapped[list[str]] = mapped_column(JSON, default=list)
    source_tag: Mapped[str] = mapped_column(String(80), default="Edital BACEN")
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    subject: Mapped["Subject"] = relationship(back_populates="topics")


class StudyResource(Base):
    """Public study resource (video playlist, PDF, PCI/Gran link, official doc)."""

    __tablename__ = "study_resources"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(300))
    resource_type: Mapped[str] = mapped_column(String(40))  # video, pdf, artigo, provas, curso
    provider: Mapped[str] = mapped_column(String(100))  # Gran Cursos, PCI Concursos, EV.G/ENAP, BCB, YouTube
    url: Mapped[str] = mapped_column(String(500))
    description: Mapped[str] = mapped_column(Text, default="")
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)

    subject: Mapped["Subject"] = relationship(back_populates="resources")


class Question(Base):
    """Practice question (FGV, Cebraspe, Cesgranrio, BACEN)."""

    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    topic_id: Mapped[int | None] = mapped_column(ForeignKey("topics.id", ondelete="SET NULL"), nullable=True)
    topic_tag: Mapped[str] = mapped_column(String(200), default="")
    banca: Mapped[str] = mapped_column(String(50), index=True)  # FGV, Cebraspe, Cesgranrio
    orgao: Mapped[str] = mapped_column(String(120))  # BACEN, TCU, TCE, SEFAZ, CGU
    year: Mapped[int] = mapped_column(Integer, default=2024)
    cargo: Mapped[str] = mapped_column(String(120), default="Auditor / Analista TI")
    difficulty: Mapped[str] = mapped_column(String(30), default="Média")  # Fácil, Média, Difícil
    is_real: Mapped[bool] = mapped_column(Boolean, default=False)
    statement: Mapped[str] = mapped_column(Text)
    options: Mapped[list[dict]] = mapped_column(JSON)  # [{"key": "A", "text": "..."}, ...]
    correct_key: Mapped[str] = mapped_column(String(5))
    explanation: Mapped[str] = mapped_column(Text)
    fgv_tip: Mapped[str] = mapped_column(Text, default="")

    subject: Mapped["Subject"] = relationship(back_populates="questions")


class QuestionAttempt(Base):
    """Recorded user answer to a question."""

    __tablename__ = "question_attempts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"))
    selected_key: Mapped[str] = mapped_column(String(5))
    is_correct: Mapped[bool] = mapped_column(Boolean)
    simulado_id: Mapped[int | None] = mapped_column(ForeignKey("simulado_sessions.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class SimuladoSession(Base):
    """Mock exam (simulado) session with results."""

    __tablename__ = "simulado_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200))
    banca_filter: Mapped[str] = mapped_column(String(50), default="Todas")
    exam_mode: Mapped[str] = mapped_column(String(40), default="fgv")  # fgv, cebraspe, custom
    time_limit_seconds: Mapped[int] = mapped_column(Integer, default=0)
    total_questions: Mapped[int] = mapped_column(Integer)
    correct_count: Mapped[int] = mapped_column(Integer, default=0)
    score_percent: Mapped[float] = mapped_column(default=0.0)
    duration_seconds: Mapped[int] = mapped_column(Integer, default=0)
    question_ids: Mapped[list[int]] = mapped_column(JSON, default=list)
    answers: Mapped[dict] = mapped_column(JSON, default=dict)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
