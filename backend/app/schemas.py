"""Pydantic v2 request and response schemas."""

from datetime import datetime
from pydantic import BaseModel, ConfigDict


class SubtopicLinkOut(BaseModel):
    title: str
    url: str
    source: str
    kind: str = "artigo"


class TopicOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    subject_id: int
    title: str
    subtopics: list[str]
    source_tag: str
    order_index: int
    completed: bool
    topic_links: list[SubtopicLinkOut] = []
    subtopic_links: dict[str, list[SubtopicLinkOut]] = {}


class ResourceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    subject_id: int
    title: str
    resource_type: str
    provider: str
    url: str
    description: str
    order_index: int
    completed: bool


class TopicSummaryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    subtopics: list[str]


class SubjectSummaryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    slug: str
    name: str
    category: str
    cargo_focus: str
    weight_priority: int
    order_index: int
    description: str
    fgv_notes: str
    total_topics: int
    completed_topics: int
    total_resources: int
    completed_resources: int
    question_count: int
    topics: list[TopicSummaryOut] = []


class SubjectDetailOut(SubjectSummaryOut):
    topics: list[TopicOut]
    resources: list[ResourceOut]


class QuestionOption(BaseModel):
    key: str
    text: str


class QuestionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    subject_id: int
    subject_name: str
    topic_id: int | None = None
    topic_tag: str = ""
    banca: str
    orgao: str
    year: int
    cargo: str
    difficulty: str
    is_real: bool = False
    statement: str
    options: list[QuestionOption]


class PaginatedQuestionsOut(BaseModel):
    items: list[QuestionOut]
    total: int
    page: int
    page_size: int
    total_pages: int


class AnswerSubmitIn(BaseModel):
    selected_key: str


class AnswerResultOut(BaseModel):
    question_id: int
    selected_key: str
    correct_key: str
    is_correct: bool
    explanation: str
    fgv_tip: str


class SimuladoCreateIn(BaseModel):
    title: str = "Simulado BACEN Auditor (Padrão FGV)"
    banca: str | None = None
    subject_id: int | None = None
    topic_id: int | None = None
    subtopic: str | None = None
    category: str | None = None
    is_real: bool | None = None
    exam_mode: str = "fgv"
    time_limit_seconds: int = 0
    only_wrong: bool = False
    count: int = 10


class SimuladoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    banca_filter: str
    exam_mode: str = "fgv"
    time_limit_seconds: int = 0
    total_questions: int
    correct_count: int
    score_percent: float
    duration_seconds: int
    completed: bool
    created_at: datetime
    questions: list[QuestionOut] = []


class SimuladoSubmitIn(BaseModel):
    answers: dict[str, str]
    duration_seconds: int = 0


class SimuladoReviewItem(BaseModel):
    question_id: int
    subject_name: str
    topic_tag: str = ""
    banca: str
    orgao: str = ""
    year: int = 2024
    cargo: str = ""
    is_real: bool = False
    statement: str
    options: list[QuestionOption] = []
    selected_key: str | None
    correct_key: str
    is_correct: bool
    explanation: str
    fgv_tip: str


class SubjectBreakdown(BaseModel):
    subject_name: str
    total: int
    correct: int
    percent: float


class SimuladoResultOut(BaseModel):
    id: int
    title: str
    exam_mode: str = "fgv"
    total_questions: int
    correct_count: int
    wrong_count: int = 0
    blank_count: int = 0
    net_score: float = 0.0
    score_percent: float
    passed: bool = False
    pass_criteria: str = ""
    duration_seconds: int
    breakdown: list[SubjectBreakdown]
    review: list[SimuladoReviewItem]


class DashboardOut(BaseModel):
    total_topics: int
    completed_topics: int
    total_resources: int
    completed_resources: int
    total_attempts: int
    correct_attempts: int
    wrong_question_count: int = 0
    accuracy_percent: float
    simulados_completed: int
    banca_stats: list[dict]
    subject_stats: list[dict]
