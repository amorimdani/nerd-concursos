import type {
  AnswerResult,
  DashboardData,
  PaginatedQuestions,
  Question,
  SimuladoResult,
  SimuladoSession,
  StudyResource,
  SubjectDetail,
  SubjectSummary,
  Topic,
} from "./types";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const err = await res.text();
    throw new Error(err || `HTTP ${res.status}`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  getDashboard: () => request<DashboardData>("/api/dashboard"),
  getSubjects: (cargoFocus?: string) => {
    const q = cargoFocus && cargoFocus !== "Todos" ? `?cargo_focus=${encodeURIComponent(cargoFocus)}` : "";
    return request<SubjectSummary[]>(`/api/subjects${q}`);
  },
  getSubject: (slug: string) => request<SubjectDetail>(`/api/subjects/${slug}`),
  searchTopics: (q: string) =>
    request<
      {
        subject_slug: string;
        subject_name: string;
        topic_id: number;
        topic_title: string;
        matching_subtopics: string[];
      }[]
    >(`/api/subjects/search?q=${encodeURIComponent(q)}`),
  toggleTopic: (id: number) => request<Topic>(`/api/subjects/topics/${id}/toggle`, { method: "PATCH" }),
  toggleResource: (id: number) => request<StudyResource>(`/api/subjects/resources/${id}/toggle`, { method: "PATCH" }),
  getQuestions: (params: {
    banca?: string;
    subject_id?: number;
    topic_id?: number;
    subtopic?: string;
    difficulty?: string;
    is_real?: boolean;
    status?: string;
    search?: string;
  }) => {
    const sp = new URLSearchParams();
    if (params.banca && params.banca !== "Todas") sp.set("banca", params.banca);
    if (params.subject_id) sp.set("subject_id", String(params.subject_id));
    if (params.topic_id) sp.set("topic_id", String(params.topic_id));
    if (params.subtopic) sp.set("subtopic", params.subtopic);
    if (params.difficulty && params.difficulty !== "Todas") sp.set("difficulty", params.difficulty);
    if (params.is_real !== undefined) sp.set("is_real", String(params.is_real));
    if (params.status && params.status !== "all") sp.set("status", params.status);
    if (params.search && params.search.trim()) sp.set("search", params.search.trim());
    const qs = sp.toString();
    return request<Question[]>(`/api/questions${qs ? `?${qs}` : ""}`);
  },
  getQuestionsPaged: (params: {
    banca?: string;
    subject_id?: number;
    topic_id?: number;
    subtopic?: string;
    difficulty?: string;
    is_real?: boolean;
    status?: string;
    search?: string;
    page?: number;
    page_size?: number;
  }) => {
    const sp = new URLSearchParams();
    if (params.banca && params.banca !== "Todas") sp.set("banca", params.banca);
    if (params.subject_id) sp.set("subject_id", String(params.subject_id));
    if (params.topic_id) sp.set("topic_id", String(params.topic_id));
    if (params.subtopic) sp.set("subtopic", params.subtopic);
    if (params.difficulty && params.difficulty !== "Todas") sp.set("difficulty", params.difficulty);
    if (params.is_real !== undefined) sp.set("is_real", String(params.is_real));
    if (params.status && params.status !== "all") sp.set("status", params.status);
    if (params.search && params.search.trim()) sp.set("search", params.search.trim());
    if (params.page) sp.set("page", String(params.page));
    if (params.page_size) sp.set("page_size", String(params.page_size));
    const qs = sp.toString();
    return request<PaginatedQuestions>(`/api/questions/paged${qs ? `?${qs}` : ""}`);
  },
  answerQuestion: (id: number, selected_key: string) =>
    request<AnswerResult>(`/api/questions/${id}/answer`, {
      method: "POST",
      body: JSON.stringify({ selected_key }),
    }),
  getSimulados: () => request<SimuladoSession[]>("/api/simulados"),
  createSimulado: (body: {
    title: string;
    banca?: string;
    subject_id?: number;
    topic_id?: number;
    subtopic?: string;
    is_real?: boolean;
    exam_mode?: string;
    time_limit_seconds?: number;
    only_wrong?: boolean;
    count: number;
  }) => request<SimuladoSession>("/api/simulados", { method: "POST", body: JSON.stringify(body) }),
  getSimuladoResult: (id: number) => request<SimuladoResult>(`/api/simulados/${id}/result`),
  submitSimulado: (id: number, answers: Record<string, string>, duration_seconds: number) =>
    request<SimuladoResult>(`/api/simulados/${id}/submit`, {
      method: "POST",
      body: JSON.stringify({ answers, duration_seconds }),
    }),
};
