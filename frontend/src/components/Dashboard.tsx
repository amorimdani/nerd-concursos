import type { DashboardData, NavigateContext, SubjectSummary } from "../types";
import { AlertCircle, ArrowRight, BookOpen, CheckCircle2, Sparkles, Target, Timer, TrendingUp } from "lucide-react";

interface Props {
  data: DashboardData | null;
  subjects: SubjectSummary[];
  onNavigate: (tab: "subjects" | "questions" | "simulado" | "fgv" | "status", ctx?: string | NavigateContext) => void;
}

export function Dashboard({ data, subjects, onNavigate }: Props) {
  const topicPct = data && data.total_topics ? Math.round((data.completed_topics / data.total_topics) * 100) : 0;
  const auditorTiSubjects = subjects.filter((s) => s.cargo_focus === "Auditor TI" || s.cargo_focus === "Ambos");
  const wrongCount = data?.wrong_question_count ?? 0;

  const sortedSubjectStats = [...(data?.subject_stats ?? [])].sort((a, b) => a.percent - b.percent);
  const weakestStat = sortedSubjectStats[0];
  const weakestSubjectObj = weakestStat
    ? subjects.find((s) => s.name === weakestStat.subject)
    : undefined;

  const nextPrioritySubject = auditorTiSubjects.find(
    (s) => s.weight_priority === 3 && s.completed_topics < s.total_topics
  ) ?? auditorTiSubjects.find((s) => s.completed_topics < s.total_topics);

  const recommendedAction = (() => {
    if (wrongCount >= 3) {
      return {
        label: "Revisar Caderno de Erros",
        description: `Você tem ${wrongCount} questões erradas recentemente. Refazer esses itens agora é a forma mais rápida de subir sua nota.`,
        cta: "Iniciar revisão dos erros",
        onClick: () => onNavigate("simulado", { autoStartWrongSimulado: true }),
      };
    }
    if (weakestStat && weakestStat.total >= 2 && weakestStat.percent < 65) {
      return {
        label: `Reforçar ${weakestStat.subject}`,
        description: `Seu aproveitamento atual está em ${weakestStat.percent}% (${weakestStat.correct}/${weakestStat.total}). Pratique mais questões FGV desta matéria.`,
        cta: "Treinar esta matéria",
        onClick: () => onNavigate("questions", { subjectId: weakestSubjectObj?.id, banca: "FGV" }),
      };
    }
    if (nextPrioritySubject) {
      return {
        label: `Avançar em ${nextPrioritySubject.name}`,
        description: `Matéria prioritária com ${nextPrioritySubject.completed_topics}/${nextPrioritySubject.total_topics} tópicos concluídos.`,
        cta: "Abrir trilha da matéria",
        onClick: () => onNavigate("subjects", { slug: nextPrioritySubject.slug }),
      };
    }
    return {
      label: "Fazer Simulado Padrão FGV",
      description: "Teste seu ritmo de prova com cronômetro regressivo e cartão-resposta oficial.",
      cta: "Iniciar simulado agora",
      onClick: () => onNavigate("simulado", { presetExamMode: "fgv" }),
    };
  })();

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <span className="inline-flex items-center gap-1.5 rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-medium text-emerald-700 border border-emerald-200">
            Reta Final • Edital previsto até 30/12/2026 • Banca FGV
          </span>
          <h1 className="mt-2 text-2xl font-semibold tracking-tight text-zinc-900">
            BACEN — Auditor (Área TI)
          </h1>
          <p className="text-sm text-zinc-500">
            Antigo Analista de TI • Trilha ordenada, caderno de erros e simulado no padrão FGV.
          </p>
        </div>
        <div className="flex flex-wrap gap-2">
          {wrongCount > 0 && (
            <button
              onClick={() => onNavigate("questions", { status: "wrong" })}
              className="inline-flex items-center gap-1.5 rounded-lg border border-rose-200 bg-rose-50 px-3.5 py-2 text-sm font-medium text-rose-700 hover:bg-rose-100 transition"
            >
              <AlertCircle className="h-4 w-4" />
              Erros ({wrongCount})
            </button>
          )}
          <button
            onClick={() => onNavigate("questions")}
            className="rounded-lg border border-zinc-200 bg-white px-3.5 py-2 text-sm font-medium text-zinc-700 hover:bg-zinc-50 transition"
          >
            Resolver Questões
          </button>
          <button
            onClick={() => onNavigate("simulado")}
            className="rounded-lg bg-zinc-900 px-3.5 py-2 text-sm font-medium text-white hover:bg-zinc-800 transition"
          >
            Iniciar Simulado
          </button>
        </div>
      </div>

      <div className="rounded-xl border border-zinc-900 bg-zinc-900 text-white p-5 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div className="space-y-1">
          <div className="inline-flex items-center gap-1.5 text-[11px] font-semibold uppercase tracking-wider text-emerald-400">
            <Sparkles className="h-3.5 w-3.5" /> Próximo Passo Recomendado
          </div>
          <h2 className="text-base font-semibold">{recommendedAction.label}</h2>
          <p className="text-xs text-zinc-300 max-w-2xl">{recommendedAction.description}</p>
        </div>
        <button
          onClick={recommendedAction.onClick}
          className="inline-flex items-center justify-center gap-2 rounded-lg bg-white px-4 py-2 text-xs font-semibold text-zinc-900 hover:bg-zinc-100 transition shrink-0"
        >
          {recommendedAction.cta}
          <ArrowRight className="h-3.5 w-3.5" />
        </button>
      </div>

      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Tópicos Concluídos</span>
            <BookOpen className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">
            {data?.completed_topics ?? 0} <span className="text-sm font-normal text-zinc-400">/ {data?.total_topics ?? 0}</span>
          </p>
          <div className="mt-2 h-1.5 w-full rounded-full bg-zinc-100">
            <div className="h-1.5 rounded-full bg-emerald-600 transition-all" style={{ width: `${topicPct}%` }} />
          </div>
        </div>

        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Aproveitamento</span>
            <Target className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">{data?.accuracy_percent ?? 0}%</p>
          <p className="mt-1 text-xs text-zinc-500">
            {data?.correct_attempts ?? 0} acertos de {data?.total_attempts ?? 0} questões
          </p>
        </div>

        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Playlist Pública</span>
            <CheckCircle2 className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">
            {data?.completed_resources ?? 0} <span className="text-sm font-normal text-zinc-400">/ {data?.total_resources ?? 0}</span>
          </p>
          <p className="mt-1 text-xs text-zinc-500">Aulas, PDFs e provas estudadas</p>
        </div>

        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Simulados</span>
            <Timer className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">{data?.simulados_completed ?? 0}</p>
          <p className="mt-1 text-xs text-zinc-500">
            {wrongCount > 0 ? `${wrongCount} questões no caderno de erros` : "Provas completas finalizadas"}
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2 rounded-xl border border-zinc-200 bg-white p-5">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-sm font-semibold text-zinc-900">Prioridade de Estudo — Auditor TI (FGV)</h2>
            <button onClick={() => onNavigate("subjects")} className="text-xs font-medium text-emerald-700 hover:underline">
              Ver todas →
            </button>
          </div>
          <div className="divide-y divide-zinc-100">
            {auditorTiSubjects.slice(0, 6).map((s) => {
              const pct = s.total_topics ? Math.round((s.completed_topics / s.total_topics) * 100) : 0;
              return (
                <button
                  key={s.id}
                  onClick={() => onNavigate("subjects", s.slug)}
                  className="w-full py-3 flex items-center justify-between text-left hover:bg-zinc-50/70 px-2 rounded-lg transition"
                >
                  <div className="min-w-0 pr-4">
                    <div className="flex items-center gap-2">
                      <span className="text-sm font-medium text-zinc-900 truncate">{s.name}</span>
                      {s.weight_priority === 3 && (
                        <span className="rounded bg-amber-50 px-1.5 py-0.5 text-[10px] font-semibold text-amber-700 border border-amber-200">
                          PESO ALTO
                        </span>
                      )}
                    </div>
                    <p className="text-xs text-zinc-500 truncate">{s.category} • {s.total_topics} tópicos • {s.question_count} questões</p>
                  </div>
                  <div className="flex items-center gap-3 shrink-0">
                    <div className="w-20 h-1.5 rounded-full bg-zinc-100">
                      <div className="h-1.5 rounded-full bg-zinc-900" style={{ width: `${pct}%` }} />
                    </div>
                    <span className="text-xs font-medium text-zinc-600 w-8 text-right">{pct}%</span>
                  </div>
                </button>
              );
            })}
          </div>
        </div>

        <div className="space-y-4">
          <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-4">
            <div className="flex items-center gap-2">
              <TrendingUp className="h-4 w-4 text-zinc-700" />
              <h2 className="text-sm font-semibold text-zinc-900">Desempenho por Banca</h2>
            </div>
            {data && data.banca_stats.length > 0 ? (
              <div className="space-y-3">
                {data.banca_stats.map((b) => (
                  <div key={b.banca} className="space-y-1">
                    <div className="flex justify-between text-xs">
                      <span className="font-medium text-zinc-700">{b.banca}</span>
                      <span className="text-zinc-500">{b.correct}/{b.total} ({b.percent}%)</span>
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
            ) : (
              <p className="text-xs text-zinc-500">
                Resolva questões ou faça um simulado para acompanhar sua taxa de acerto na FGV vs Cebraspe/Cesgranrio.
              </p>
            )}
            <div className="pt-3 border-t border-zinc-100">
              <button
                onClick={() => onNavigate("fgv")}
                className="w-full rounded-lg bg-zinc-100 px-3 py-2 text-xs font-medium text-zinc-800 hover:bg-zinc-200 transition"
              >
                Entender o Padrão FGV →
              </button>
            </div>
          </div>

          <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
            <div className="flex items-center justify-between">
              <h2 className="text-sm font-semibold text-zinc-900">Desempenho por Matéria</h2>
              {weakestSubjectObj && (
                <button
                  onClick={() => onNavigate("questions", { subjectId: weakestSubjectObj.id })}
                  className="text-[11px] font-semibold text-rose-700 hover:underline"
                >
                  Reforçar →
                </button>
              )}
            </div>
            {sortedSubjectStats.length > 0 ? (
              <div className="space-y-2.5">
                {sortedSubjectStats.slice(0, 5).map((st) => {
                  const sObj = subjects.find((s) => s.name === st.subject);
                  return (
                    <button
                      key={st.subject}
                      onClick={() => onNavigate("questions", { subjectId: sObj?.id })}
                      className="w-full text-left space-y-1 hover:bg-zinc-50 p-1 -mx-1 rounded transition"
                    >
                      <div className="flex justify-between text-xs gap-2">
                        <span className="font-medium text-zinc-700 truncate">{st.subject}</span>
                        <span className="text-zinc-500 shrink-0">
                          {st.correct}/{st.total} ({st.percent}%)
                        </span>
                      </div>
                      <div className="h-1.5 rounded-full bg-zinc-100">
                        <div
                          className={`h-1.5 rounded-full ${st.percent >= 60 ? "bg-emerald-600" : "bg-rose-500"}`}
                          style={{ width: `${st.percent}%` }}
                        />
                      </div>
                    </button>
                  );
                })}
              </div>
            ) : (
              <p className="text-xs text-zinc-500">
                Assim que você responder questões, suas matérias mais fortes e mais fracas aparecerão aqui.
              </p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
