import type { DashboardData, SubjectSummary } from "../types";
import { BookOpen, CheckCircle2, Target, Timer, TrendingUp } from "lucide-react";

interface Props {
  data: DashboardData | null;
  subjects: SubjectSummary[];
  onNavigate: (tab: "subjects" | "questions" | "simulado" | "fgv", slug?: string) => void;
}

export function Dashboard({ data, subjects, onNavigate }: Props) {
  const topicPct = data && data.total_topics ? Math.round((data.completed_topics / data.total_topics) * 100) : 0;
  const auditorTiSubjects = subjects.filter((s) => s.cargo_focus === "Auditor TI" || s.cargo_focus === "Ambos");

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <span className="inline-flex items-center gap-1.5 rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-medium text-emerald-700 border border-emerald-200">
            Edital Previsto 2026/2027 • Banca FGV Contratada
          </span>
          <h1 className="mt-2 text-2xl font-semibold tracking-tight text-zinc-900">
            BACEN — Auditor (Área TI)
          </h1>
          <p className="text-sm text-zinc-500">
            Antigo Analista de TI • Trilha ordenada, materiais públicos e treino no padrão FGV.
          </p>
        </div>
        <div className="flex gap-2">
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
          <p className="mt-1 text-xs text-zinc-500">Provas completas finalizadas</p>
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
                    <div className="h-1.5 rounded-full bg-emerald-600" style={{ width: `${b.percent}%` }} />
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
      </div>
    </div>
  );
}
