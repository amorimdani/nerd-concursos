export interface SubtopicLink {
  title: string;
  url: string;
  source: string;
  kind: "artigo" | "doc" | "lei" | "guia" | "curso" | "busca" | string;
}

export interface Topic {
  id: number;
  subject_id: number;
  title: string;
  subtopics: string[];
  source_tag: string;
  order_index: number;
  completed: boolean;
  topic_links?: SubtopicLink[];
  subtopic_links?: Record<string, SubtopicLink[]>;
}

export interface StudyResource {
  id: number;
  subject_id: number;
  title: string;
  resource_type: string;
  provider: string;
  url: string;
  description: string;
  order_index: number;
  completed: boolean;
}

export interface TopicSummary {
  id: number;
  title: string;
  subtopics: string[];
}

export interface SubjectSummary {
  id: number;
  slug: string;
  name: string;
  category: string;
  cargo_focus: string;
  weight_priority: number;
  order_index: number;
  description: string;
  fgv_notes: string;
  total_topics: number;
  completed_topics: number;
  total_resources: number;
  completed_resources: number;
  question_count: number;
  topics?: TopicSummary[];
}

export interface SubjectDetail extends SubjectSummary {
  topics: Topic[];
  resources: StudyResource[];
}

export interface QuestionOption {
  key: string;
  text: string;
}

export interface Question {
  id: number;
  subject_id: number;
  subject_name: string;
  topic_id?: number | null;
  topic_tag?: string;
  banca: string;
  orgao: string;
  year: number;
  cargo: string;
  difficulty: string;
  is_real?: boolean;
  statement: string;
  options: QuestionOption[];
}

export interface PaginatedQuestions {
  items: Question[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface AnswerResult {
  question_id: number;
  selected_key: string;
  correct_key: string;
  is_correct: boolean;
  explanation: string;
  fgv_tip: string;
}

export interface SimuladoSession {
  id: number;
  title: string;
  banca_filter: string;
  exam_mode?: string;
  time_limit_seconds?: number;
  total_questions: number;
  correct_count: number;
  score_percent: number;
  duration_seconds: number;
  completed: boolean;
  created_at: string;
  questions: Question[];
}

export interface SimuladoResult {
  id: number;
  title: string;
  exam_mode?: string;
  total_questions: number;
  correct_count: number;
  wrong_count?: number;
  blank_count?: number;
  net_score?: number;
  score_percent: number;
  passed?: boolean;
  pass_criteria?: string;
  duration_seconds: number;
  breakdown: { subject_name: string; total: number; correct: number; percent: number }[];
  review: {
    question_id: number;
    subject_name: string;
    topic_tag?: string;
    banca: string;
    orgao?: string;
    year?: number;
    cargo?: string;
    is_real?: boolean;
    statement: string;
    options?: QuestionOption[];
    selected_key: string | null;
    correct_key: string;
    is_correct: boolean;
    explanation: string;
    fgv_tip: string;
  }[];
}

export interface DashboardData {
  total_topics: number;
  completed_topics: number;
  total_resources: number;
  completed_resources: number;
  total_attempts: number;
  correct_attempts: number;
  wrong_question_count?: number;
  accuracy_percent: number;
  simulados_completed: number;
  banca_stats: { banca: string; total: number; correct: number; percent: number }[];
  subject_stats: { subject: string; total: number; correct: number; percent: number }[];
}

export interface NavigateContext {
  slug?: string;
  subjectId?: number;
  topicId?: number;
  banca?: string;
  status?: "all" | "wrong" | "unanswered";
  search?: string;
  autoStartWrongSimulado?: boolean;
  presetExamMode?: "fgv" | "cebraspe" | "custom";
}
