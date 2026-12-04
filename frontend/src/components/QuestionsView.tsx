import { useEffect, useState } from "react";
import { api } from "../api";
import type { AnswerResult, Question, SubjectSummary } from "../types";
import { CheckCircle2, ChevronLeft, ChevronRight, Lightbulb, XCircle } from "lucide-react";

interface Props {
  subjects: SubjectSummary[];
  onAnswered: () => void;
}

const PAGE_SIZE = 10;

export function QuestionsView({ subjects, onAnswered }: Props) {
  const [banca, setBanca] = useState("Todas");
  const [origin, setOrigin] = useState<"all" | "real" | "simulated">("all");
  const [difficulty, setDifficulty] = useState("Todas");
  const [subjectId, setSubjectId] = useState<number | undefined>(undefined);
  const [topicId, setTopicId] = useState<number | undefined>(undefined);
  const [subtopic, setSubtopic] = useState<string>("");
  const [page, setPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [totalPages, setTotalPages] = useState(1);
  const [questions, setQuestions] = useState<Question[]>([]);
  const [selected, setSelected] = useState<Record<number, string>>({});
  const [results, setResults] = useState<Record<number, AnswerResult>>({});
  const [loading, setLoading] = useState(false);

  const selectedSubject = subjects.find((s) => s.id === subjectId);
  const childTopics = selectedSubject?.topics ?? [];
  const selectedTopic = childTopics.find((t) => t.id === topicId);
  const childSubtopics = selectedTopic?.subtopics ?? [];

  useEffect(() => {
    setLoading(true);
    api
      .getQuestionsPaged({
        banca,
        subject_id: subjectId,
        topic_id: topicId,
        subtopic: subtopic || undefined,
        difficulty,
        is_real: origin === "all" ? undefined : origin === "real",
        page,
        page_size: PAGE_SIZE,
      })
      .then((res) => {
        setQuestions(res.items);
        setTotal(res.total);
        setTotalPages(res.total_pages);
        if (res.page !== page) setPage(res.page);
      })
      .finally(() => setLoading(false));
  }, [banca, origin, difficulty, subjectId, topicId, subtopic, page]);

  const handleAnswer = async (qId: number) => {
    const key = selected[qId];
    if (!key) return;
    const res = await api.answerQuestion(qId, key);
    setResults((prev) => ({ ...prev, [qId]: res }));
    onAnswered();
  };

  return (
    <div className="space-y-5">
      <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <h1 className="text-xl font-semibold text-zinc-900">
            Banco de Questões Comentadas <span className="text-sm font-normal text-zinc-500">({total})</span>
          </h1>
          <p className="text-xs text-zinc-500">
            Treine questões reais da FGV e inéditas no padrão BACEN / Cebraspe / Cesgranrio.
          </p>
        </div>
        <div className="flex flex-wrap gap-2">
          <select
            value={banca}
            onChange={(e) => {
              setBanca(e.target.value);
              setPage(1);
            }}
            className="rounded-lg border border-zinc-200 bg-white px-3 py-1.5 text-xs font-medium text-zinc-700"
          >
            <option value="Todas">Todas as Bancas</option>
            <option value="FGV">FGV (Foco 2026/2027)</option>
            <option value="Cebraspe">Cebraspe (BACEN 2024)</option>
            <option value="Cesgranrio">Cesgranrio (BACEN)</option>
          </select>
          <select
            value={origin}
            onChange={(e) => {
              setOrigin(e.target.value as "all" | "real" | "simulated");
              setPage(1);
            }}
            className="rounded-lg border border-zinc-200 bg-white px-3 py-1.5 text-xs font-medium text-zinc-700"
          >
            <option value="all">Todas as Origens</option>
            <option value="real">Questões Reais</option>
            <option value="simulated">Padrão FGV (Inéditas)</option>
          </select>
          <select
            value={difficulty}
            onChange={(e) => {
              setDifficulty(e.target.value);
              setPage(1);
            }}
            className="rounded-lg border border-zinc-200 bg-white px-3 py-1.5 text-xs font-medium text-zinc-700"
          >
            <option value="Todas">Todas as Dificuldades</option>
            <option value="Fácil">Fácil</option>
            <option value="Média">Média</option>
            <option value="Difícil">Difícil</option>
          </select>
          <select
            value={subjectId ?? ""}
            onChange={(e) => {
              setSubjectId(e.target.value ? Number(e.target.value) : undefined);
              setTopicId(undefined);
              setSubtopic("");
              setPage(1);
            }}
            className="rounded-lg border border-zinc-200 bg-white px-3 py-1.5 text-xs font-medium text-zinc-700 max-w-xs"
          >
            <option value="">Todas as Matérias</option>
            {subjects.map((s) => (
              <option key={s.id} value={s.id}>
                {s.name} ({s.question_count})
              </option>
            ))}
          </select>
          {subjectId && childTopics.length > 0 && (
            <select
              value={topicId ?? ""}
              onChange={(e) => {
                setTopicId(e.target.value ? Number(e.target.value) : undefined);
                setSubtopic("");
                setPage(1);
              }}
              className="rounded-lg border border-zinc-200 bg-white px-3 py-1.5 text-xs font-medium text-zinc-700 max-w-xs"
            >
              <option value="">Todos os tópicos</option>
              {childTopics.map((t) => (
                <option key={t.id} value={t.id}>
                  {t.title}
                </option>
              ))}
            </select>
          )}
          {topicId && childSubtopics.length > 0 && (
            <select
              value={subtopic}
              onChange={(e) => {
                setSubtopic(e.target.value);
                setPage(1);
              }}
              className="rounded-lg border border-zinc-200 bg-white px-3 py-1.5 text-xs font-medium text-zinc-700 max-w-xs"
            >
              <option value="">Todos os subtópicos</option>
              {childSubtopics.map((sub) => (
                <option key={sub} value={sub}>
                  {sub}
                </option>
              ))}
            </select>
          )}
        </div>
      </div>

      {loading ? (
        <div className="rounded-xl border border-zinc-200 bg-white p-8 text-center text-sm text-zinc-500">
          Carregando questões...
        </div>
      ) : questions.length === 0 ? (
        <div className="rounded-xl border border-zinc-200 bg-white p-8 text-center text-sm text-zinc-500">
          Nenhuma questão encontrada para esses filtros.
        </div>
      ) : (
        <div className="space-y-4">
          {questions.map((q, idx) => {
            const res = results[q.id];
            const chosen = selected[q.id];
            return (
              <div key={q.id} className="rounded-xl border border-zinc-200 bg-white p-5 space-y-4">
                <div className="flex flex-wrap items-center gap-2 text-xs">
                  <span className="font-mono text-zinc-400">#{(page - 1) * PAGE_SIZE + idx + 1}</span>
                  <span className="rounded bg-zinc-900 px-2 py-0.5 font-medium text-white">{q.banca}</span>
                  <span
                    className={`rounded px-2 py-0.5 font-medium border ${
                      q.is_real
                        ? "bg-blue-50 text-blue-700 border-blue-200"
                        : "bg-amber-50 text-amber-800 border-amber-200"
                    }`}
                  >
                    {q.is_real ? "Questão Real" : "Padrão FGV (Inédita)"}
                  </span>
                  <span className="rounded bg-zinc-100 px-2 py-0.5 text-zinc-700">{q.orgao} ({q.year})</span>
                  <span className="rounded bg-emerald-50 px-2 py-0.5 text-emerald-700">{q.subject_name}</span>
                  <span className="ml-auto text-zinc-400">{q.difficulty}</span>
                </div>

                <p className="text-sm leading-relaxed text-zinc-900 whitespace-pre-line">{q.statement}</p>

                <div className="space-y-2">
                  {q.options.map((opt) => {
                    const isSelected = chosen === opt.key;
                    const isCorrectOpt = res && res.correct_key === opt.key;
                    const isWrongSelected = res && isSelected && !res.is_correct;

                    let style = "border-zinc-200 hover:bg-zinc-50";
                    if (isCorrectOpt) style = "border-emerald-500 bg-emerald-50/70";
                    else if (isWrongSelected) style = "border-rose-400 bg-rose-50/70";
                    else if (isSelected) style = "border-zinc-900 bg-zinc-50";

                    return (
                      <button
                        key={opt.key}
                        disabled={Boolean(res)}
                        onClick={() => setSelected((prev) => ({ ...prev, [q.id]: opt.key }))}
                        className={`w-full rounded-lg border p-3 text-left text-sm flex items-start gap-3 transition ${style}`}
                      >
                        <span className="font-semibold text-zinc-700 shrink-0">{opt.key})</span>
                        <span className="text-zinc-800">{opt.text}</span>
                      </button>
                    );
                  })}
                </div>

                {!res ? (
                  <button
                    disabled={!chosen}
                    onClick={() => handleAnswer(q.id)}
                    className="rounded-lg bg-zinc-900 px-4 py-2 text-xs font-medium text-white disabled:opacity-40 hover:bg-zinc-800 transition"
                  >
                    Responder
                  </button>
                ) : (
                  <div className="space-y-2.5 pt-2 border-t border-zinc-100">
                    <div className="flex items-center gap-2 text-sm font-semibold">
                      {res.is_correct ? (
                        <span className="inline-flex items-center gap-1.5 text-emerald-700">
                          <CheckCircle2 className="h-4 w-4" /> Resposta Correta! ({res.correct_key})
                        </span>
                      ) : (
                        <span className="inline-flex items-center gap-1.5 text-rose-700">
                          <XCircle className="h-4 w-4" /> Incorreta — Gabarito: {res.correct_key}
                        </span>
                      )}
                    </div>
                    <p className="text-xs leading-relaxed text-zinc-700 bg-zinc-50 p-3 rounded-lg">
                      <span className="font-semibold">Gabarito Comentado: </span>
                      {res.explanation}
                    </p>
                    {res.fgv_tip && (
                      <p className="text-xs leading-relaxed text-amber-900 bg-amber-50 border border-amber-200 p-3 rounded-lg flex gap-2">
                        <Lightbulb className="h-4 w-4 shrink-0 text-amber-600 mt-0.5" />
                        <span>
                          <span className="font-semibold">Dica Padrão FGV: </span>
                          {res.fgv_tip}
                        </span>
                      </p>
                    )}
                  </div>
                )}
              </div>
            );
          })}

          <div className="flex items-center justify-between rounded-xl border border-zinc-200 bg-white px-4 py-3 text-xs">
            <span className="text-zinc-500">
              Página <strong className="text-zinc-900">{page}</strong> de{" "}
              <strong className="text-zinc-900">{totalPages}</strong> • {total} questões
            </span>
            <div className="flex items-center gap-2">
              <button
                disabled={page <= 1}
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                className="inline-flex items-center gap-1 rounded-lg border border-zinc-200 px-3 py-1.5 font-medium text-zinc-700 disabled:opacity-40 hover:bg-zinc-50 transition"
              >
                <ChevronLeft className="h-3.5 w-3.5" /> Anterior
              </button>
              <button
                disabled={page >= totalPages}
                onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
                className="inline-flex items-center gap-1 rounded-lg border border-zinc-200 px-3 py-1.5 font-medium text-zinc-700 disabled:opacity-40 hover:bg-zinc-50 transition"
              >
                Próxima <ChevronRight className="h-3.5 w-3.5" />
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
