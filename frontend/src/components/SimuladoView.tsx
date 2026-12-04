import { useEffect, useState } from "react";
import { api } from "../api";
import type { SimuladoResult, SimuladoSession, SubjectSummary } from "../types";
import { Award, CheckCircle2, Clock, Lightbulb, MessageSquareText, Play, RotateCcw, XCircle } from "lucide-react";

interface Props {
  subjects: SubjectSummary[];
  onFinished: () => void;
}

export function SimuladoView({ subjects, onFinished }: Props) {
  const [banca, setBanca] = useState("FGV");
  const [origin, setOrigin] = useState<"all" | "real" | "simulated">("all");
  const [subjectId, setSubjectId] = useState<number | undefined>(undefined);
  const [topicId, setTopicId] = useState<number | undefined>(undefined);
  const [subtopic, setSubtopic] = useState<string>("");
  const [count, setCount] = useState(10);
  const [availableCount, setAvailableCount] = useState<number | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [active, setActive] = useState<SimuladoSession | null>(null);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [elapsed, setElapsed] = useState(0);
  const [result, setResult] = useState<SimuladoResult | null>(null);
  const [history, setHistory] = useState<SimuladoSession[]>([]);

  const selectedSubject = subjects.find((s) => s.id === subjectId);
  const childTopics = selectedSubject?.topics ?? [];
  const selectedTopic = childTopics.find((t) => t.id === topicId);
  const childSubtopics = selectedTopic?.subtopics ?? [];

  const loadHistory = () => api.getSimulados().then(setHistory);

  useEffect(() => {
    loadHistory();
  }, []);

  useEffect(() => {
    let cancelled = false;
    api
      .getQuestionsPaged({
        banca,
        subject_id: subjectId,
        topic_id: topicId,
        subtopic: subtopic || undefined,
        is_real: origin === "all" ? undefined : origin === "real",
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
  }, [banca, origin, subjectId, topicId, subtopic]);

  useEffect(() => {
    if (!active || result) return;
    const timer = setInterval(() => setElapsed((s) => s + 1), 1000);
    return () => clearInterval(timer);
  }, [active, result]);

  const startSimulado = async () => {
    setErrorMsg(null);
    setResult(null);
    setAnswers({});
    setElapsed(0);
    const scope = selectedSubject ? ` • ${selectedSubject.name}` : "";
    const title = `Simulado BACEN (${banca === "Todas" ? "Misto" : banca}${scope})`;
    try {
      const sim = await api.createSimulado({
        title,
        banca,
        subject_id: subjectId,
        topic_id: topicId,
        subtopic: subtopic || undefined,
        is_real: origin === "all" ? undefined : origin === "real",
        count,
      });
      setActive(sim);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Erro ao gerar simulado");
    }
  };

  const finishSimulado = async () => {
    if (!active) return;
    const res = await api.submitSimulado(active.id, answers, elapsed);
    setResult(res);
    loadHistory();
    onFinished();
  };

  const fmtTime = (sec: number) => {
    const m = Math.floor(sec / 60);
    const s = sec % 60;
    return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  };

  if (result) {
    return (
      <div className="space-y-6">
        <div className="rounded-xl border border-zinc-200 bg-white p-6 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div className="space-y-1">
            <div className="flex items-center gap-2 text-emerald-700 text-xs font-semibold uppercase">
              <Award className="h-4 w-4" /> Resultado do Simulado
            </div>
            <h2 className="text-2xl font-semibold text-zinc-900">
              {result.correct_count} / {result.total_questions} acertos ({result.score_percent}%)
            </h2>
            <p className="text-xs text-zinc-500">Tempo total: {fmtTime(result.duration_seconds)}</p>
          </div>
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

        <div className="rounded-xl border border-zinc-200 bg-white p-5">
          <h3 className="text-sm font-semibold text-zinc-900 mb-3">Desempenho por Matéria</h3>
          <div className="space-y-2.5">
            {result.breakdown.map((b) => (
              <div key={b.subject_name} className="space-y-1">
                <div className="flex justify-between text-xs">
                  <span className="font-medium text-zinc-800">{b.subject_name}</span>
                  <span className="text-zinc-500">{b.correct}/{b.total} ({b.percent}%)</span>
                </div>
                <div className="h-1.5 rounded-full bg-zinc-100">
                  <div className="h-1.5 rounded-full bg-emerald-600" style={{ width: `${b.percent}%` }} />
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="space-y-4">
          <h3 className="text-sm font-semibold text-zinc-900">Revisão Comentada (Gabarito Padrão FGV)</h3>
          {result.review.map((item, idx) => (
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
                ) : (
                  <span className="inline-flex items-center gap-1 text-rose-700 font-medium">
                    <XCircle className="h-3.5 w-3.5" /> Marcou {item.selected_key || "—"} | Gabarito: {item.correct_key}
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
          ))}
        </div>
      </div>
    );
  }

  if (active) {
    const answeredCount = Object.keys(answers).length;
    return (
      <div className="space-y-5">
        <div className="sticky top-0 z-10 rounded-xl border border-zinc-200 bg-white/95 backdrop-blur p-4 flex items-center justify-between">
          <div>
            <h2 className="text-sm font-semibold text-zinc-900">{active.title}</h2>
            <p className="text-xs text-zinc-500">
              {answeredCount} de {active.questions.length} respondidas
            </p>
          </div>
          <div className="flex items-center gap-3">
            <span className="inline-flex items-center gap-1.5 rounded-lg bg-zinc-100 px-3 py-1.5 text-xs font-mono font-medium text-zinc-800">
              <Clock className="h-3.5 w-3.5" /> {fmtTime(elapsed)}
            </span>
            <button
              onClick={finishSimulado}
              className="rounded-lg bg-emerald-600 px-4 py-1.5 text-xs font-medium text-white hover:bg-emerald-700 transition"
            >
              Finalizar e Corrigir
            </button>
          </div>
        </div>

        <div className="space-y-4">
          {active.questions.map((q, idx) => (
            <div key={q.id} className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
              <div className="flex flex-wrap items-center gap-2 text-xs text-zinc-500">
                <span className="font-semibold text-zinc-900">Questão {idx + 1}</span>
                <span>•</span>
                <span>{q.banca}</span>
                <span
                  className={`rounded px-2 py-0.5 font-medium border ${
                    q.is_real
                      ? "bg-blue-50 text-blue-700 border-blue-200"
                      : "bg-amber-50 text-amber-800 border-amber-200"
                  }`}
                >
                  {q.is_real ? "Questão Real" : "Padrão FGV (Inédita)"}
                </span>
                <span>•</span>
                <span>{q.subject_name}</span>
              </div>
              <p className="text-sm text-zinc-900 whitespace-pre-line">{q.statement}</p>
              <div className="space-y-1.5">
                {q.options.map((opt) => {
                  const isSel = answers[String(q.id)] === opt.key;
                  return (
                    <button
                      key={opt.key}
                      onClick={() => setAnswers((prev) => ({ ...prev, [String(q.id)]: opt.key }))}
                      className={`w-full rounded-lg border p-2.5 text-left text-sm flex gap-2.5 transition ${
                        isSel ? "border-zinc-900 bg-zinc-900/5 font-medium" : "border-zinc-200 hover:bg-zinc-50"
                      }`}
                    >
                      <span className="shrink-0">{opt.key})</span>
                      <span>{opt.text}</span>
                    </button>
                  );
                })}
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-xl font-semibold text-zinc-900">Simulado Cronometrado</h1>
        <p className="text-xs text-zinc-500">Monte sua prova, controle o tempo e receba diagnóstico por matéria.</p>
      </div>

      <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-4">
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-5 items-end">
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
              <option value="real">Somente Questões Reais</option>
              <option value="simulated">Padrão FGV (Inéditas)</option>
            </select>
          </div>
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
          <div>
            <label className="block text-xs font-medium text-zinc-600 mb-1">Qtd. Questões</label>
            <select
              value={count}
              onChange={(e) => setCount(Number(e.target.value))}
              className="w-full rounded-lg border border-zinc-200 px-3 py-2 text-sm"
            >
              <option value={5}>5 questões (Rápido)</option>
              <option value={10}>10 questões</option>
              <option value={20}>20 questões</option>
              <option value={30}>30 questões</option>
              <option value={50}>50 questões</option>
            </select>
          </div>
          <button
            onClick={startSimulado}
            disabled={availableCount === 0}
            className="inline-flex items-center justify-center gap-2 rounded-lg bg-zinc-900 px-4 py-2 text-sm font-medium text-white hover:bg-zinc-800 disabled:opacity-40 transition"
          >
            <Play className="h-4 w-4" /> Gerar Simulado
          </button>
        </div>

        {availableCount !== null && (
          <p className={`text-xs ${availableCount === 0 ? "text-rose-600 font-medium" : "text-zinc-500"}`}>
            {availableCount === 0
              ? "Nenhuma questão disponível para esta combinação de filtros."
              : `Questões disponíveis para este filtro: ${availableCount}`}
          </p>
        )}

        {subjectId && childTopics.length > 0 && (
          <div className="pt-3 border-t border-zinc-100 grid grid-cols-1 gap-4 sm:grid-cols-2">
            <div>
              <label className="block text-xs font-medium text-zinc-600 mb-1">
                Matéria Filha ({selectedSubject?.name})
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
                <option value="">Todos os tópicos de {selectedSubject?.name}</option>
                {childTopics.map((t) => (
                  <option key={t.id} value={t.id}>
                    {t.title}
                  </option>
                ))}
              </select>
            </div>

            {topicId && childSubtopics.length > 0 && (
              <div>
                <label className="block text-xs font-medium text-zinc-600 mb-1">
                  Subtópico Específico
                </label>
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
        )}

        {errorMsg && (
          <p className="text-xs text-rose-700 bg-rose-50 border border-rose-200 rounded-lg px-3 py-2">
            {errorMsg}
          </p>
        )}
      </div>

      {history.length > 0 && (
        <div className="rounded-xl border border-zinc-200 bg-white p-5">
          <h2 className="text-sm font-semibold text-zinc-900 mb-3">Histórico Recente</h2>
          <div className="divide-y divide-zinc-100">
            {history.filter((h) => h.completed).map((h) => (
              <div key={h.id} className="py-2.5 flex items-center justify-between text-xs">
                <div>
                  <span className="font-medium text-zinc-800">{h.title}</span>
                  <span className="ml-2 text-zinc-400">{h.banca_filter}</span>
                </div>
                <div className="flex items-center gap-4">
                  <span className="text-zinc-500">{fmtTime(h.duration_seconds)}</span>
                  <span className="font-semibold text-emerald-700">
                    {h.correct_count}/{h.total_questions} ({h.score_percent}%)
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
