import { useCallback, useEffect, useMemo, useState } from "react";
import { api } from "../api";
import type { NavigateContext, Question, SimuladoResult, SimuladoSession, SubjectSummary } from "../types";
import {
  AlertTriangle,
  Award,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Clock,
  Flag,
  Layers,
  LayoutList,
  Lightbulb,
  MessageSquareText,
  Play,
  RotateCcw,
  Scissors,
  ShieldCheck,
  Target,
  XCircle,
  Zap,
} from "lucide-react";

interface Props {
  subjects: SubjectSummary[];
  initialContext?: NavigateContext;
  wrongQuestionCount?: number;
  onFinished: () => void;
}

type ExamMode = "fgv" | "cebraspe" | "custom";
type ViewMode = "single" | "list";
type ReviewFilter = "all" | "wrong" | "blank" | "correct";

const KEY_TO_LETTER = ["A", "B", "C", "D", "E"];

export function SimuladoView({ subjects, initialContext, wrongQuestionCount = 0, onFinished }: Props) {
  const [banca, setBanca] = useState(initialContext?.banca || "FGV");
  const [examMode, setExamMode] = useState<ExamMode>(initialContext?.presetExamMode || "fgv");
  const [origin, setOrigin] = useState<"all" | "real" | "simulated">("all");
  const [subjectId, setSubjectId] = useState<number | undefined>(initialContext?.subjectId);
  const [topicId, setTopicId] = useState<number | undefined>(initialContext?.topicId);
  const [subtopic, setSubtopic] = useState<string>("");
  const [onlyWrong, setOnlyWrong] = useState(Boolean(initialContext?.autoStartWrongSimulado));
  const [count, setCount] = useState(10);
  const [timeLimitMinutes, setTimeLimitMinutes] = useState(30);
  const [availableCount, setAvailableCount] = useState<number | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [active, setActive] = useState<SimuladoSession | null>(null);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [flagged, setFlagged] = useState<Record<number, boolean>>({});
  const [eliminated, setEliminated] = useState<Record<number, Record<string, boolean>>>({});
  const [currentIdx, setCurrentIdx] = useState(0);
  const [viewMode, setViewMode] = useState<ViewMode>("single");
  const [elapsed, setElapsed] = useState(0);
  const [showConfirmSubmit, setShowConfirmSubmit] = useState(false);
  const [timeExpiredNotice, setTimeExpiredNotice] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  const [result, setResult] = useState<SimuladoResult | null>(null);
  const [reviewFilter, setReviewFilter] = useState<ReviewFilter>("all");
  const [history, setHistory] = useState<SimuladoSession[]>([]);
  const [loadingHistoryId, setLoadingHistoryId] = useState<number | null>(null);

  const selectedSubject = subjects.find((s) => s.id === subjectId);
  const childTopics = selectedSubject?.topics ?? [];
  const selectedTopic = childTopics.find((t) => t.id === topicId);
  const childSubtopics = selectedTopic?.subtopics ?? [];

  const loadHistory = useCallback(() => {
    api.getSimulados().then(setHistory).catch(console.error);
  }, []);

  useEffect(() => {
    loadHistory();
  }, [loadHistory]);

  // Adjust default suggested time per mode/count when user changes them
  useEffect(() => {
    if (examMode === "cebraspe") {
      setTimeLimitMinutes(Math.max(5, Math.ceil(count * 2.5)));
    } else if (examMode === "fgv") {
      setTimeLimitMinutes(Math.max(10, count * 3));
    }
  }, [examMode, count]);

  useEffect(() => {
    let cancelled = false;
    api
      .getQuestionsPaged({
        banca,
        subject_id: subjectId,
        topic_id: topicId,
        subtopic: subtopic || undefined,
        is_real: origin === "all" ? undefined : origin === "real",
        status: onlyWrong ? "wrong" : undefined,
        page: 1,
        page_size: 1,
      })
      .then((res) => {
        if (!cancelled) setAvailableCount(res.total);
      })
      .catch(() => {
        if (!cancelled) setAvailableCount(null);
      });
    return () => {
      cancelled = true;
    };
  }, [banca, origin, subjectId, topicId, subtopic, onlyWrong]);

  const timeLimitSec = active?.time_limit_seconds ?? 0;
  const remainingSec = timeLimitSec > 0 ? Math.max(0, timeLimitSec - elapsed) : 0;
  const remainingRatio = timeLimitSec > 0 ? remainingSec / timeLimitSec : 1;

  useEffect(() => {
    if (!active || result) return;
    const timer = setInterval(() => {
      setElapsed((s) => {
        const next = s + 1;
        if (timeLimitSec > 0 && next >= timeLimitSec) {
          setTimeExpiredNotice(true);
        }
        return next;
      });
    }, 1000);
    return () => clearInterval(timer);
  }, [active, result, timeLimitSec]);

  const startWithConfig = useCallback(
    async (opts: {
      title: string;
      banca: string;
      exam_mode: ExamMode;
      subject_id?: number;
      topic_id?: number;
      subtopic?: string;
      is_real?: boolean;
      only_wrong?: boolean;
      count: number;
      time_limit_seconds: number;
    }) => {
      setErrorMsg(null);
      setResult(null);
      setAnswers({});
      setFlagged({});
      setEliminated({});
      setCurrentIdx(0);
      setElapsed(0);
      setTimeExpiredNotice(false);
      setShowConfirmSubmit(false);
      setReviewFilter("all");
      try {
        const sim = await api.createSimulado(opts);
        setActive(sim);
      } catch (err) {
        setErrorMsg(err instanceof Error ? err.message : "Erro ao gerar simulado");
      }
    },
    []
  );

  // Auto-start error notebook simulado when navigated from dashboard/result
  useEffect(() => {
    if (initialContext?.autoStartWrongSimulado) {
      startWithConfig({
        title: "Caderno de Erros — Revisão Focada",
        banca: "Todas",
        exam_mode: "fgv",
        only_wrong: true,
        count: 20,
        time_limit_seconds: 30 * 60,
      });
    }
  }, [initialContext?.autoStartWrongSimulado, startWithConfig]);

  const startSimulado = () => {
    const scope = selectedSubject ? ` • ${selectedSubject.name}` : "";
    const modeLabel = examMode === "cebraspe" ? "Cebraspe" : examMode === "fgv" ? "Padrão FGV" : "Personalizado";
    const wrongLabel = onlyWrong ? " • Caderno de Erros" : "";
    const title = `Simulado BACEN (${modeLabel} • ${banca === "Todas" ? "Misto" : banca}${scope}${wrongLabel})`;
    startWithConfig({
      title,
      banca,
      exam_mode: examMode,
      subject_id: subjectId,
      topic_id: topicId,
      subtopic: subtopic || undefined,
      is_real: origin === "all" ? undefined : origin === "real",
      only_wrong: onlyWrong,
      count,
      time_limit_seconds: Math.max(0, timeLimitMinutes * 60),
    });
  };

  const applyPreset = (preset: "fgv20" | "fgv50" | "cebraspe20" | "quick10" | "wrong") => {
    if (preset === "fgv20") {
      setBanca("FGV");
      setExamMode("fgv");
      setOnlyWrong(false);
      setCount(20);
      setTimeLimitMinutes(60);
      startWithConfig({
        title: "Prova Oficial BACEN — Padrão FGV (20q)",
        banca: "FGV",
        exam_mode: "fgv",
        count: 20,
        time_limit_seconds: 60 * 60,
      });
    } else if (preset === "fgv50") {
      setBanca("FGV");
      setExamMode("fgv");
      setOnlyWrong(false);
      setCount(50);
      setTimeLimitMinutes(150);
      startWithConfig({
        title: "Prova Oficial BACEN — Padrão FGV (50q)",
        banca: "FGV",
        exam_mode: "fgv",
        count: 50,
        time_limit_seconds: 150 * 60,
      });
    } else if (preset === "cebraspe20") {
      setBanca("Todas");
      setExamMode("cebraspe");
      setOnlyWrong(false);
      setCount(20);
      setTimeLimitMinutes(50);
      startWithConfig({
        title: "Simulado Estilo Cebraspe (1 errada anula 1 certa)",
        banca: "Todas",
        exam_mode: "cebraspe",
        count: 20,
        time_limit_seconds: 50 * 60,
      });
    } else if (preset === "quick10") {
      setBanca("Todas");
      setExamMode("custom");
      setOnlyWrong(false);
      setCount(10);
      setTimeLimitMinutes(30);
      startWithConfig({
        title: "Treino Rápido Cronometrado (10q)",
        banca: "Todas",
        exam_mode: "custom",
        count: 10,
        time_limit_seconds: 30 * 60,
      });
    } else {
      startWithConfig({
        title: "Caderno de Erros — Revisão Focada",
        banca: "Todas",
        exam_mode: "fgv",
        only_wrong: true,
        count: 20,
        time_limit_seconds: 30 * 60,
      });
    }
  };

  const finishSimulado = async () => {
    if (!active || submitting) return;
    setSubmitting(true);
    setShowConfirmSubmit(false);
    try {
      const res = await api.submitSimulado(active.id, answers, elapsed);
      setResult(res);
      setReviewFilter("all");
      loadHistory();
      onFinished();
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Erro ao corrigir simulado");
    } finally {
      setSubmitting(false);
    }
  };

  const openHistoryResult = async (id: number) => {
    setLoadingHistoryId(id);
    setErrorMsg(null);
    try {
      const res = await api.getSimuladoResult(id);
      setResult(res);
      setReviewFilter("all");
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Não foi possível abrir o resultado");
    } finally {
      setLoadingHistoryId(null);
    }
  };

  const toggleAnswer = useCallback((questionId: number, key: string) => {
    setAnswers((prev) => {
      const k = String(questionId);
      if (prev[k] === key) {
        const copy = { ...prev };
        delete copy[k];
        return copy;
      }
      return { ...prev, [k]: key };
    });
  }, []);

  const toggleFlag = useCallback((questionId: number) => {
    setFlagged((prev) => ({ ...prev, [questionId]: !prev[questionId] }));
  }, []);

  const toggleEliminate = useCallback((questionId: number, key: string) => {
    setEliminated((prev) => {
      const qMap = { ...(prev[questionId] || {}) };
      qMap[key] = !qMap[key];
      return { ...prev, [questionId]: qMap };
    });
  }, []);

  // Keyboard shortcuts during active single-question exam mode
  useEffect(() => {
    if (!active || result || showConfirmSubmit) return;
    const onKeyDown = (e: KeyboardEvent) => {
      const tag = (e.target as HTMLElement | null)?.tagName;
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
      const q = active.questions[currentIdx];
      if (!q) return;

      const upper = e.key.toUpperCase();
      if (KEY_TO_LETTER.includes(upper) && q.options.some((o) => o.key.toUpperCase() === upper)) {
        e.preventDefault();
        toggleAnswer(q.id, upper);
      } else if (e.key === "ArrowRight") {
        e.preventDefault();
        setCurrentIdx((i) => Math.min(active.questions.length - 1, i + 1));
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        setCurrentIdx((i) => Math.max(0, i - 1));
      } else if (upper === "F") {
        e.preventDefault();
        toggleFlag(q.id);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [active, result, showConfirmSubmit, currentIdx, toggleAnswer, toggleFlag]);

  const fmtTime = (sec: number) => {
    const h = Math.floor(sec / 3600);
    const m = Math.floor((sec % 3600) / 60);
    const s = sec % 60;
    if (h > 0) {
      return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    }
    return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  };

  const filteredReview = useMemo(() => {
    if (!result) return [];
    if (reviewFilter === "correct") return result.review.filter((i) => i.is_correct);
    if (reviewFilter === "wrong") return result.review.filter((i) => !i.is_correct && i.selected_key !== null);
    if (reviewFilter === "blank") return result.review.filter((i) => i.selected_key === null);
    return result.review;
  }, [result, reviewFilter]);

  const renderQuestionCard = (q: Question, idx: number, showNavButtons: boolean) => {
    const isFlagged = Boolean(flagged[q.id]);
    const qElim = eliminated[q.id] || {};
    const selectedKey = answers[String(q.id)];

    return (
      <div key={q.id} className="rounded-xl border border-zinc-200 bg-white p-5 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex flex-wrap items-center gap-2 text-xs text-zinc-500">
            <span className="font-semibold text-zinc-900">
              Questão {idx + 1} / {active?.questions.length}
            </span>
            <span>•</span>
            <span className="rounded bg-zinc-900 px-2 py-0.5 text-[11px] font-medium text-white">{q.banca}</span>
            <span
              className={`rounded px-2 py-0.5 font-medium border ${
                q.is_real
                  ? "bg-blue-50 text-blue-700 border-blue-200"
                  : "bg-amber-50 text-amber-800 border-amber-200"
              }`}
            >
              {q.is_real ? "Questão Real" : "Padrão FGV (Inédita)"}
            </span>
            <span className="rounded bg-emerald-50 px-2 py-0.5 text-emerald-700 font-medium">{q.subject_name}</span>
          </div>

          <button
            onClick={() => toggleFlag(q.id)}
            className={`inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1 text-[11px] font-medium transition ${
              isFlagged
                ? "border-amber-300 bg-amber-50 text-amber-800"
                : "border-zinc-200 text-zinc-500 hover:bg-zinc-50 hover:text-zinc-800"
            }`}
            title="Atalho: tecla F"
          >
            <Flag className="h-3.5 w-3.5" />
            {isFlagged ? "Marcada p/ Revisão" : "Marcar p/ Revisão"}
          </button>
        </div>

        <p className="text-sm leading-relaxed text-zinc-900 whitespace-pre-line">{q.statement}</p>

        <div className="space-y-2">
          {q.options.map((opt) => {
            const isSel = selectedKey === opt.key;
            const isElim = Boolean(qElim[opt.key]);
            return (
              <div
                key={opt.key}
                onContextMenu={(e) => {
                  e.preventDefault();
                  toggleEliminate(q.id, opt.key);
                }}
                className={`flex items-stretch rounded-lg border transition overflow-hidden ${
                  isSel
                    ? "border-zinc-900 bg-zinc-900/5"
                    : isElim
                      ? "border-zinc-100 bg-zinc-50/70 opacity-60"
                      : "border-zinc-200 hover:bg-zinc-50"
                }`}
              >
                <button
                  onClick={() => toggleAnswer(q.id, opt.key)}
                  className={`flex-1 p-3 text-left text-sm flex gap-2.5 items-start ${
                    isSel ? "font-medium text-zinc-900" : isElim ? "line-through text-zinc-400" : "text-zinc-800"
                  }`}
                >
                  <span
                    className={`mt-0.5 inline-flex h-5 w-5 shrink-0 items-center justify-center rounded-full border text-[11px] font-semibold ${
                      isSel ? "border-zinc-900 bg-zinc-900 text-white" : "border-zinc-300 text-zinc-600"
                    }`}
                  >
                    {opt.key}
                  </span>
                  <span className="leading-relaxed">{opt.text}</span>
                </button>
                <button
                  onClick={() => toggleEliminate(q.id, opt.key)}
                  title={isElim ? "Restaurar alternativa" : "Eliminar alternativa (ou clique direito)"}
                  className={`px-2.5 border-l transition flex items-center justify-center ${
                    isElim
                      ? "border-zinc-200 bg-zinc-100 text-rose-600"
                      : "border-zinc-100 text-zinc-300 hover:text-zinc-600 hover:bg-zinc-100"
                  }`}
                >
                  <Scissors className="h-3.5 w-3.5" />
                </button>
              </div>
            );
          })}
        </div>

        <div className="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-zinc-100 text-[11px] text-zinc-500">
          <span>
            {selectedKey ? (
              <>
                Marcada: <strong className="text-zinc-900">{selectedKey}</strong> (clique novamente para deixar em branco)
              </>
            ) : (
              "Em branco • Dica: clique direito ou use a tesoura para riscar alternativas"
            )}
          </span>
          {showNavButtons && active && (
            <div className="flex items-center gap-2">
              <button
                disabled={idx <= 0}
                onClick={() => setCurrentIdx((i) => Math.max(0, i - 1))}
                className="inline-flex items-center gap-1 rounded-lg border border-zinc-200 px-3 py-1.5 text-xs font-medium text-zinc-700 disabled:opacity-40 hover:bg-zinc-50"
              >
                <ChevronLeft className="h-3.5 w-3.5" /> Anterior
              </button>
              {idx < active.questions.length - 1 ? (
                <button
                  onClick={() => setCurrentIdx((i) => Math.min(active.questions.length - 1, i + 1))}
                  className="inline-flex items-center gap-1 rounded-lg bg-zinc-900 px-3 py-1.5 text-xs font-medium text-white hover:bg-zinc-800"
                >
                  Próxima <ChevronRight className="h-3.5 w-3.5" />
                </button>
              ) : (
                <button
                  onClick={() => setShowConfirmSubmit(true)}
                  className="inline-flex items-center gap-1 rounded-lg bg-emerald-600 px-3 py-1.5 text-xs font-medium text-white hover:bg-emerald-700"
                >
                  Entregar Prova
                </button>
              )}
            </div>
          )}
        </div>
      </div>
    );
  };

  if (result) {
    const avgSec = result.total_questions > 0 ? Math.round(result.duration_seconds / result.total_questions) : 0;
    const wrongCountRes = result.wrong_count ?? result.review.filter((i) => !i.is_correct && i.selected_key !== null).length;
    const blankCountRes = result.blank_count ?? result.review.filter((i) => i.selected_key === null).length;
    const isCebraspe = result.exam_mode === "cebraspe";
    const passed = result.passed ?? result.score_percent >= 60;

    return (
      <div className="space-y-6">
        <div
          className={`rounded-xl border p-6 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between ${
            passed ? "border-emerald-200 bg-emerald-50/60" : "border-rose-200 bg-rose-50/60"
          }`}
        >
          <div className="space-y-1.5">
            <div className="flex flex-wrap items-center gap-2">
              <span
                className={`inline-flex items-center gap-1.5 rounded-full px-2.5 py-0.5 text-[11px] font-semibold uppercase ${
                  passed ? "bg-emerald-600 text-white" : "bg-rose-600 text-white"
                }`}
              >
                <Award className="h-3.5 w-3.5" />
                {passed ? "Aprovado no Corte" : "Abaixo do Corte"}
              </span>
              <span className="text-xs font-medium text-zinc-600">{result.title}</span>
            </div>
            <h2 className="text-2xl font-semibold text-zinc-900">
              {isCebraspe ? (
                <>
                  {result.net_score ?? Math.max(0, result.correct_count - wrongCountRes)} pts líquidos ({result.score_percent}%)
                </>
              ) : (
                <>
                  {result.correct_count} / {result.total_questions} acertos ({result.score_percent}%)
                </>
              )}
            </h2>
            <p className="text-xs text-zinc-600">
              {result.pass_criteria || "Corte de referência: 60% de aproveitamento"}
            </p>
          </div>
          <div className="flex flex-wrap gap-2">
            {wrongCountRes > 0 && (
              <button
                onClick={() => applyPreset("wrong")}
                className="inline-flex items-center gap-1.5 rounded-lg border border-rose-300 bg-white px-3.5 py-2 text-xs font-medium text-rose-700 hover:bg-rose-50"
              >
                <AlertTriangle className="h-3.5 w-3.5" /> Refazer apenas os erros
              </button>
            )}
            <button
              onClick={() => {
                setActive(null);
                setResult(null);
              }}
              className="inline-flex items-center gap-2 rounded-lg bg-zinc-900 px-4 py-2 text-xs font-medium text-white hover:bg-zinc-800"
            >
              <RotateCcw className="h-3.5 w-3.5" /> Novo Simulado
            </button>
          </div>
        </div>

        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          <div className="rounded-xl border border-zinc-200 bg-white p-4">
            <p className="text-[11px] uppercase tracking-wider text-zinc-500 font-medium">Acertos</p>
            <p className="mt-1 text-xl font-semibold text-emerald-700">{result.correct_count}</p>
          </div>
          <div className="rounded-xl border border-zinc-200 bg-white p-4">
            <p className="text-[11px] uppercase tracking-wider text-zinc-500 font-medium">Erros</p>
            <p className="mt-1 text-xl font-semibold text-rose-700">{wrongCountRes}</p>
          </div>
          <div className="rounded-xl border border-zinc-200 bg-white p-4">
            <p className="text-[11px] uppercase tracking-wider text-zinc-500 font-medium">Em Branco</p>
            <p className="mt-1 text-xl font-semibold text-zinc-700">{blankCountRes}</p>
          </div>
          <div className="rounded-xl border border-zinc-200 bg-white p-4">
            <p className="text-[11px] uppercase tracking-wider text-zinc-500 font-medium">Tempo Total / Médio</p>
            <p className="mt-1 text-xl font-semibold text-zinc-900">{fmtTime(result.duration_seconds)}</p>
            <p className="text-[11px] text-zinc-500">{fmtTime(avgSec)} / questão</p>
          </div>
        </div>

        <div className="rounded-xl border border-zinc-200 bg-white p-5">
          <h3 className="text-sm font-semibold text-zinc-900 mb-3">Desempenho por Matéria</h3>
          <div className="space-y-2.5">
            {result.breakdown.map((b) => (
              <div key={b.subject_name} className="space-y-1">
                <div className="flex justify-between text-xs">
                  <span className="font-medium text-zinc-800">{b.subject_name}</span>
                  <span className="text-zinc-500">
                    {b.correct}/{b.total} ({b.percent}%)
                  </span>
                </div>
                <div className="h-1.5 rounded-full bg-zinc-100">
                  <div
                    className={`h-1.5 rounded-full ${b.percent >= 60 ? "bg-emerald-600" : "bg-amber-500"}`}
                    style={{ width: `${b.percent}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h3 className="text-sm font-semibold text-zinc-900">Revisão Comentada (Gabarito Padrão FGV)</h3>
            <div className="inline-flex rounded-lg border border-zinc-200 bg-white p-0.5 text-xs">
              {(
                [
                  ["all", `Todas (${result.review.length})`],
                  ["wrong", `Erros (${wrongCountRes})`],
                  ["blank", `Em branco (${blankCountRes})`],
                  ["correct", `Acertos (${result.correct_count})`],
                ] as const
              ).map(([key, label]) => (
                <button
                  key={key}
                  onClick={() => setReviewFilter(key)}
                  className={`rounded-md px-2.5 py-1 font-medium transition ${
                    reviewFilter === key ? "bg-zinc-900 text-white" : "text-zinc-600 hover:text-zinc-900"
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>
          </div>

          {filteredReview.length === 0 ? (
            <div className="rounded-xl border border-zinc-200 bg-white p-8 text-center text-xs text-zinc-500">
              Nenhuma questão neste filtro de revisão.
            </div>
          ) : (
            filteredReview.map((item, idx) => (
              <div key={item.question_id} className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="font-medium text-zinc-600">
                      #{idx + 1} • {item.banca}
                      {item.orgao ? ` (${item.orgao}${item.year ? ` - ${item.year}` : ""})` : ""} • {item.subject_name}
                      {item.topic_tag ? ` • ${item.topic_tag}` : ""}
                    </span>
                    <span
                      className={`rounded px-2 py-0.5 font-medium border ${
                        item.is_real
                          ? "bg-blue-50 text-blue-700 border-blue-200"
                          : "bg-amber-50 text-amber-800 border-amber-200"
                      }`}
                    >
                      {item.is_real ? "Questão Real" : "Padrão FGV (Inédita)"}
                    </span>
                  </div>
                  {item.is_correct ? (
                    <span className="inline-flex items-center gap-1 text-emerald-700 font-medium">
                      <CheckCircle2 className="h-3.5 w-3.5" /> Acertou ({item.selected_key})
                    </span>
                  ) : item.selected_key === null ? (
                    <span className="inline-flex items-center gap-1 text-zinc-600 font-medium">
                      Em branco | Gabarito: {item.correct_key}
                    </span>
                  ) : (
                    <span className="inline-flex items-center gap-1 text-rose-700 font-medium">
                      <XCircle className="h-3.5 w-3.5" /> Marcou {item.selected_key} | Gabarito: {item.correct_key}
                    </span>
                  )}
                </div>
                <p className="text-sm text-zinc-900 whitespace-pre-line">{item.statement}</p>

                {item.options && item.options.length > 0 && (
                  <div className="space-y-1.5">
                    {item.options.map((opt) => {
                      const isCorrectOpt = opt.key.toUpperCase() === item.correct_key.toUpperCase();
                      const isSelectedWrong =
                        item.selected_key && opt.key.toUpperCase() === item.selected_key.toUpperCase() && !isCorrectOpt;
                      const optClass = isCorrectOpt
                        ? "border-emerald-300 bg-emerald-50 text-emerald-900 font-medium"
                        : isSelectedWrong
                          ? "border-rose-300 bg-rose-50 text-rose-900"
                          : "border-zinc-200 bg-white text-zinc-600";
                      return (
                        <div key={opt.key} className={`rounded-lg border px-3 py-2 text-xs flex gap-2 ${optClass}`}>
                          <span className="shrink-0 font-semibold">{opt.key})</span>
                          <span>{opt.text}</span>
                        </div>
                      );
                    })}
                  </div>
                )}

                <div className="rounded-lg bg-zinc-50 border border-zinc-200 p-3 space-y-1">
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-zinc-800">
                    <MessageSquareText className="h-3.5 w-3.5 text-emerald-700" />
                    Resposta Comentada
                  </div>
                  <p className="text-xs text-zinc-700 leading-relaxed whitespace-pre-line">{item.explanation}</p>
                </div>

                {item.fgv_tip && (
                  <div className="rounded-lg bg-amber-50 border border-amber-200 p-3 space-y-1">
                    <div className="flex items-center gap-1.5 text-xs font-semibold text-amber-900">
                      <Lightbulb className="h-3.5 w-3.5 text-amber-600" />
                      Dica Padrão FGV
                    </div>
                    <p className="text-xs text-amber-900 leading-relaxed">{item.fgv_tip}</p>
                  </div>
                )}
              </div>
            ))
          )}
        </div>
      </div>
    );
  }

  if (active) {
    const answeredCount = Object.keys(answers).length;
    const blankCount = active.questions.length - answeredCount;
    const flaggedCount = active.questions.filter((q) => flagged[q.id]).length;
    const timerTone =
      timeLimitSec === 0
        ? "bg-zinc-100 text-zinc-800"
        : remainingRatio <= 0.05
          ? "bg-rose-100 text-rose-800 animate-pulse"
          : remainingRatio <= 0.2
            ? "bg-amber-100 text-amber-800"
            : "bg-zinc-100 text-zinc-800";
    const progressPct = Math.round((answeredCount / Math.max(1, active.questions.length)) * 100);

    return (
      <div className="space-y-4">
        <div className="sticky top-0 z-20 rounded-xl border border-zinc-200 bg-white/95 backdrop-blur p-4 space-y-2.5 shadow-xs">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <div className="flex flex-wrap items-center gap-2">
                <h2 className="text-sm font-semibold text-zinc-900">{active.title}</h2>
                {active.exam_mode === "cebraspe" && (
                  <span className="rounded bg-amber-50 border border-amber-200 px-2 py-0.5 text-[10px] font-semibold text-amber-800">
                    1 errada anula 1 certa
                  </span>
                )}
              </div>
              <p className="text-xs text-zinc-500">
                {answeredCount} de {active.questions.length} respondidas ({progressPct}%)
                {flaggedCount > 0 ? ` • ${flaggedCount} p/ revisão` : ""}
              </p>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <div className="inline-flex rounded-lg border border-zinc-200 bg-zinc-50 p-0.5 text-xs">
                <button
                  onClick={() => setViewMode("single")}
                  className={`inline-flex items-center gap-1 rounded-md px-2.5 py-1 font-medium transition ${
                    viewMode === "single" ? "bg-white text-zinc-900 shadow-xs" : "text-zinc-500"
                  }`}
                >
                  <Layers className="h-3.5 w-3.5" /> Modo Prova
                </button>
                <button
                  onClick={() => setViewMode("list")}
                  className={`inline-flex items-center gap-1 rounded-md px-2.5 py-1 font-medium transition ${
                    viewMode === "list" ? "bg-white text-zinc-900 shadow-xs" : "text-zinc-500"
                  }`}
                >
                  <LayoutList className="h-3.5 w-3.5" /> Lista
                </button>
              </div>

              <span
                className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-mono font-semibold ${timerTone}`}
                title={timeLimitSec > 0 ? "Tempo restante" : "Tempo decorrido"}
              >
                <Clock className="h-3.5 w-3.5" />
                {timeLimitSec > 0 ? fmtTime(remainingSec) : fmtTime(elapsed)}
              </span>

              <button
                onClick={() => setShowConfirmSubmit(true)}
                className="rounded-lg bg-emerald-600 px-4 py-1.5 text-xs font-medium text-white hover:bg-emerald-700 transition"
              >
                Entregar Prova
              </button>
            </div>
          </div>

          {timeLimitSec > 0 && (
            <div className="h-1.5 w-full rounded-full bg-zinc-100 overflow-hidden">
              <div
                className={`h-full transition-all ${
                  remainingRatio <= 0.05 ? "bg-rose-500" : remainingRatio <= 0.2 ? "bg-amber-500" : "bg-emerald-600"
                }`}
                style={{ width: `${Math.round(remainingRatio * 100)}%` }}
              />
            </div>
          )}

          {timeExpiredNotice && (
            <div className="rounded-lg border border-rose-300 bg-rose-50 px-3 py-2 text-xs text-rose-800 flex items-center justify-between gap-2">
              <span className="flex items-center gap-2 font-medium">
                <AlertTriangle className="h-4 w-4 shrink-0" />
                Tempo limite esgotado! Em prova real, o cartão-resposta seria recolhido agora.
              </span>
              <button
                onClick={finishSimulado}
                className="rounded bg-rose-700 px-2.5 py-1 text-[11px] font-semibold text-white hover:bg-rose-800 shrink-0"
              >
                Finalizar agora
              </button>
            </div>
          )}
        </div>

        <div className="grid grid-cols-1 gap-5 lg:grid-cols-12 items-start">
          <div className="lg:col-span-9 space-y-4">
            {viewMode === "single"
              ? renderQuestionCard(active.questions[currentIdx], currentIdx, true)
              : active.questions.map((q, idx) => renderQuestionCard(q, idx, false))}
          </div>

          <aside className="lg:col-span-3 lg:sticky lg:top-28 rounded-xl border border-zinc-200 bg-white p-4 space-y-4">
            <div>
              <h3 className="text-xs font-semibold text-zinc-900 uppercase tracking-wider">Cartão-Resposta</h3>
              <p className="text-[11px] text-zinc-500 mt-0.5">
                {answeredCount} marcadas • {blankCount} em branco
              </p>
            </div>

            <div className="grid grid-cols-5 gap-1.5">
              {active.questions.map((q, idx) => {
                const isAnswered = Boolean(answers[String(q.id)]);
                const isFlag = Boolean(flagged[q.id]);
                const isCurrent = viewMode === "single" && idx === currentIdx;
                let cls = "border-zinc-200 bg-white text-zinc-600 hover:bg-zinc-50";
                if (isFlag) cls = "border-amber-400 bg-amber-50 text-amber-900 font-semibold";
                else if (isAnswered) cls = "border-emerald-600 bg-emerald-600 text-white font-semibold";
                return (
                  <button
                    key={q.id}
                    onClick={() => {
                      setCurrentIdx(idx);
                      setViewMode("single");
                    }}
                    className={`relative h-8 rounded-lg border text-xs transition ${cls} ${
                      isCurrent ? "ring-2 ring-zinc-900 ring-offset-1" : ""
                    }`}
                  >
                    {idx + 1}
                    {isFlag && isAnswered && (
                      <span className="absolute -top-1 -right-1 h-2.5 w-2.5 rounded-full bg-emerald-600 border border-white" />
                    )}
                  </button>
                );
              })}
            </div>

            <div className="space-y-1.5 pt-2 border-t border-zinc-100 text-[11px] text-zinc-500">
              <div className="flex items-center gap-2">
                <span className="h-3 w-3 rounded bg-emerald-600" /> Respondida
              </div>
              <div className="flex items-center gap-2">
                <span className="h-3 w-3 rounded border border-amber-400 bg-amber-50" /> Marcada p/ revisão
              </div>
              <div className="flex items-center gap-2">
                <span className="h-3 w-3 rounded border border-zinc-200 bg-white" /> Em branco
              </div>
            </div>

            <div className="pt-2 border-t border-zinc-100 text-[10px] text-zinc-400 space-y-1">
              <p className="font-semibold text-zinc-500 uppercase tracking-wider">Atalhos de Teclado</p>
              <p><kbd className="rounded bg-zinc-100 px-1 py-0.5 text-zinc-700">A–E</kbd> marcar alternativa</p>
              <p><kbd className="rounded bg-zinc-100 px-1 py-0.5 text-zinc-700">← / →</kbd> navegar questões</p>
              <p><kbd className="rounded bg-zinc-100 px-1 py-0.5 text-zinc-700">F</kbd> marcar para revisão</p>
            </div>
          </aside>
        </div>

        {showConfirmSubmit && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-zinc-900/40 backdrop-blur-xs p-4">
            <div className="w-full max-w-md rounded-2xl border border-zinc-200 bg-white p-6 space-y-4 shadow-xl">
              <h3 className="text-base font-semibold text-zinc-900">Entregar Cartão-Resposta?</h3>
              <div className="space-y-2 text-xs text-zinc-600">
                <p>
                  Você respondeu <strong className="text-zinc-900">{answeredCount}</strong> de{" "}
                  <strong className="text-zinc-900">{active.questions.length}</strong> questões.
                </p>
                {blankCount > 0 && (
                  <p className="rounded-lg bg-zinc-50 border border-zinc-200 px-3 py-2 text-zinc-700">
                    <strong>{blankCount}</strong> questão(ões) ainda estão <strong>em branco</strong>.
                    {active.exam_mode === "cebraspe" && " No modo Cebraspe, em branco não desconta ponto."}
                  </p>
                )}
                {flaggedCount > 0 && (
                  <p className="rounded-lg bg-amber-50 border border-amber-200 px-3 py-2 text-amber-900">
                    <strong>{flaggedCount}</strong> questão(ões) estão marcadas para revisão.
                  </p>
                )}
              </div>
              <div className="flex justify-end gap-2 pt-2">
                <button
                  onClick={() => setShowConfirmSubmit(false)}
                  className="rounded-lg border border-zinc-200 px-4 py-2 text-xs font-medium text-zinc-700 hover:bg-zinc-50"
                >
                  Continuar Prova
                </button>
                <button
                  disabled={submitting}
                  onClick={finishSimulado}
                  className="rounded-lg bg-emerald-600 px-4 py-2 text-xs font-medium text-white hover:bg-emerald-700 disabled:opacity-50"
                >
                  {submitting ? "Corrigindo..." : "Confirmar e Corrigir"}
                </button>
              </div>
            </div>
          </div>
        )}
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-xl font-semibold text-zinc-900">Simulado Realista de Prova</h1>
        <p className="text-xs text-zinc-500">
          Escolha um formato oficial pronto ou monte uma prova personalizada com cartão-resposta, cronômetro regressivo e correção comentada.
        </p>
      </div>

      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <button
          onClick={() => applyPreset("fgv20")}
          className="text-left rounded-xl border border-zinc-200 bg-white p-4 space-y-2 hover:border-zinc-900 transition group"
        >
          <div className="flex items-center justify-between">
            <span className="inline-flex h-8 w-8 items-center justify-center rounded-lg bg-zinc-900 text-white">
              <ShieldCheck className="h-4 w-4" />
            </span>
            <span className="rounded-full bg-emerald-50 border border-emerald-200 px-2 py-0.5 text-[10px] font-semibold text-emerald-700">
              OFICIAL FGV
            </span>
          </div>
          <p className="text-sm font-semibold text-zinc-900 group-hover:underline">Prova Padrão FGV (20q)</p>
          <p className="text-xs text-zinc-500">3 min/questão (60 min) • Corte mínimo 60%</p>
        </button>

        <button
          onClick={() => applyPreset("cebraspe20")}
          className="text-left rounded-xl border border-zinc-200 bg-white p-4 space-y-2 hover:border-amber-500 transition group"
        >
          <div className="flex items-center justify-between">
            <span className="inline-flex h-8 w-8 items-center justify-center rounded-lg bg-amber-500 text-white">
              <Target className="h-4 w-4" />
            </span>
            <span className="rounded-full bg-amber-50 border border-amber-200 px-2 py-0.5 text-[10px] font-semibold text-amber-800">
              PENALIDADE
            </span>
          </div>
          <p className="text-sm font-semibold text-zinc-900 group-hover:underline">Estilo Cebraspe (20q)</p>
          <p className="text-xs text-zinc-500">1 errada anula 1 certa • 50 min regressivo</p>
        </button>

        <button
          onClick={() => applyPreset("quick10")}
          className="text-left rounded-xl border border-zinc-200 bg-white p-4 space-y-2 hover:border-blue-500 transition group"
        >
          <div className="flex items-center justify-between">
            <span className="inline-flex h-8 w-8 items-center justify-center rounded-lg bg-blue-600 text-white">
              <Zap className="h-4 w-4" />
            </span>
            <span className="rounded-full bg-blue-50 border border-blue-200 px-2 py-0.5 text-[10px] font-semibold text-blue-700">
              EXPRESSO
            </span>
          </div>
          <p className="text-sm font-semibold text-zinc-900 group-hover:underline">Treino Rápido (10q)</p>
          <p className="text-xs text-zinc-500">30 min • Misto FGV + BACEN para revisão diária</p>
        </button>

        <button
          disabled={wrongQuestionCount === 0}
          onClick={() => applyPreset("wrong")}
          className="text-left rounded-xl border border-rose-200 bg-rose-50/40 p-4 space-y-2 hover:border-rose-400 disabled:opacity-50 disabled:hover:border-rose-200 transition group"
        >
          <div className="flex items-center justify-between">
            <span className="inline-flex h-8 w-8 items-center justify-center rounded-lg bg-rose-600 text-white">
              <AlertTriangle className="h-4 w-4" />
            </span>
            <span className="rounded-full bg-white border border-rose-200 px-2 py-0.5 text-[10px] font-semibold text-rose-700">
              {wrongQuestionCount} erros
            </span>
          </div>
          <p className="text-sm font-semibold text-zinc-900 group-hover:underline">Caderno de Erros</p>
          <p className="text-xs text-zinc-500">Refaça apenas questões que você errou recentemente</p>
        </button>
      </div>

      <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-sm font-semibold text-zinc-900">Montar Prova Personalizada</h2>
          <button
            onClick={() => applyPreset("fgv50")}
            className="text-xs font-medium text-emerald-700 hover:underline"
          >
            Maratona FGV 50 questões (2h30) →
          </button>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-3 lg:grid-cols-6 items-end">
          <div>
            <label className="block text-xs font-medium text-zinc-600 mb-1">Modo de Correção</label>
            <select
              value={examMode}
              onChange={(e) => setExamMode(e.target.value as ExamMode)}
              className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
            >
              <option value="fgv">FGV (Múltipla Escolha)</option>
              <option value="cebraspe">Cebraspe (1 errada = -1)</option>
              <option value="custom">Livre / Personalizado</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium text-zinc-600 mb-1">Banca</label>
            <select
              value={banca}
              onChange={(e) => setBanca(e.target.value)}
              className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
            >
              <option value="FGV">FGV</option>
              <option value="Todas">Misto (FGV + BACEN)</option>
              <option value="Cebraspe">Cebraspe</option>
              <option value="Cesgranrio">Cesgranrio</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium text-zinc-600 mb-1">Origem</label>
            <select
              value={origin}
              onChange={(e) => setOrigin(e.target.value as "all" | "real" | "simulated")}
              className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
            >
              <option value="all">Todas (Reais + Inéditas)</option>
              <option value="real">Somente Reais</option>
              <option value="simulated">Padrão FGV (Inéditas)</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium text-zinc-600 mb-1">Qtd. Questões</label>
            <select
              value={count}
              onChange={(e) => setCount(Number(e.target.value))}
              className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
            >
              <option value={5}>5 questões</option>
              <option value={10}>10 questões</option>
              <option value={20}>20 questões</option>
              <option value={30}>30 questões</option>
              <option value={50}>50 questões</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium text-zinc-600 mb-1">Tempo Limite (min)</label>
            <input
              type="number"
              min={0}
              max={300}
              value={timeLimitMinutes}
              onChange={(e) => setTimeLimitMinutes(Math.max(0, Number(e.target.value) || 0))}
              className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
              title="Use 0 para cronômetro livre"
            />
          </div>
          <button
            onClick={startSimulado}
            disabled={availableCount === 0}
            className="inline-flex items-center justify-center gap-2 rounded-lg bg-zinc-900 px-4 py-2 text-sm font-medium text-white hover:bg-zinc-800 disabled:opacity-40 transition"
          >
            <Play className="h-4 w-4" /> Iniciar
          </button>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 pt-2 border-t border-zinc-100">
          <div>
            <label className="block text-xs font-medium text-zinc-600 mb-1">Matéria</label>
            <select
              value={subjectId ?? ""}
              onChange={(e) => {
                const next = e.target.value ? Number(e.target.value) : undefined;
                setSubjectId(next);
                setTopicId(undefined);
                setSubtopic("");
              }}
              className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
            >
              <option value="">Todas (Prova Completa)</option>
              {subjects.map((s) => (
                <option key={s.id} value={s.id}>
                  {s.name} ({s.question_count})
                </option>
              ))}
            </select>
          </div>

          {subjectId && childTopics.length > 0 && (
            <div>
              <label className="block text-xs font-medium text-zinc-600 mb-1">
                Tópico ({selectedSubject?.name})
              </label>
              <select
                value={topicId ?? ""}
                onChange={(e) => {
                  const nextTopic = e.target.value ? Number(e.target.value) : undefined;
                  setTopicId(nextTopic);
                  setSubtopic("");
                }}
                className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
              >
                <option value="">Todos os tópicos</option>
                {childTopics.map((t) => (
                  <option key={t.id} value={t.id}>
                    {t.title}
                  </option>
                ))}
              </select>
            </div>
          )}

          {topicId && childSubtopics.length > 0 && (
            <div>
              <label className="block text-xs font-medium text-zinc-600 mb-1">Subtópico</label>
              <select
                value={subtopic}
                onChange={(e) => setSubtopic(e.target.value)}
                className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
              >
                <option value="">Todos os subtópicos</option>
                {childSubtopics.map((sub) => (
                  <option key={sub} value={sub}>
                    {sub}
                  </option>
                ))}
              </select>
            </div>
          )}
        </div>

        <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
          <label className="inline-flex items-center gap-2 text-zinc-700 cursor-pointer">
            <input
              type="checkbox"
              checked={onlyWrong}
              onChange={(e) => setOnlyWrong(e.target.checked)}
              className="rounded border-zinc-300"
            />
            Somente questões do Caderno de Erros
          </label>
          {availableCount !== null && (
            <span className={availableCount === 0 ? "text-rose-600 font-medium" : "text-zinc-500"}>
              {availableCount === 0
                ? "Nenhuma questão disponível para esta combinação."
                : `Questões disponíveis: ${availableCount}`}
            </span>
          )}
        </div>

        {errorMsg && (
          <p className="text-xs text-rose-700 bg-rose-50 border border-rose-200 rounded-lg px-3 py-2">{errorMsg}</p>
        )}
      </div>

      {history.filter((h) => h.completed).length > 0 && (
        <div className="rounded-xl border border-zinc-200 bg-white p-5">
          <div className="flex items-center justify-between mb-3">
            <h2 className="text-sm font-semibold text-zinc-900">Histórico Recente</h2>
            <span className="text-[11px] text-zinc-400">Clique em um simulado para revisar</span>
          </div>
          <div className="divide-y divide-zinc-100">
            {history
              .filter((h) => h.completed)
              .map((h) => (
                <button
                  key={h.id}
                  onClick={() => openHistoryResult(h.id)}
                  className="w-full py-2.5 px-2 -mx-2 rounded-lg flex items-center justify-between text-xs hover:bg-zinc-50 transition text-left"
                >
                  <div className="min-w-0 pr-4">
                    <span className="font-medium text-zinc-800">{h.title}</span>
                    <span className="ml-2 text-zinc-400">
                      {h.banca_filter}
                      {h.exam_mode === "cebraspe" ? " • Cebraspe" : ""}
                    </span>
                  </div>
                  <div className="flex items-center gap-4 shrink-0">
                    <span className="text-zinc-500">{fmtTime(h.duration_seconds)}</span>
                    <span
                      className={`font-semibold ${
                        h.score_percent >= 60 ? "text-emerald-700" : "text-rose-700"
                      }`}
                    >
                      {loadingHistoryId === h.id
                        ? "Abrindo..."
                        : `${h.correct_count}/${h.total_questions} (${h.score_percent}%)`}
                    </span>
                  </div>
                </button>
              ))}
          </div>
        </div>
      )}
    </div>
  );
}
