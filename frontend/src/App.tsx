import { useCallback, useEffect, useState } from "react";
import { api } from "./api";
import type { DashboardData, NavigateContext, SubjectSummary } from "./types";
import { Dashboard } from "./components/Dashboard";
import { SubjectsView } from "./components/SubjectsView";
import { QuestionsView } from "./components/QuestionsView";
import { SimuladoView } from "./components/SimuladoView";
import { FgvPatternView } from "./components/FgvPatternView";
import { ConcursoStatusView } from "./components/ConcursoStatusView";
import { AlertCircle, BookOpen, Compass, HelpCircle, Landmark, LayoutDashboard, Radio, Timer } from "lucide-react";

type Tab = "dashboard" | "subjects" | "questions" | "simulado" | "fgv" | "status";

export default function App() {
  const [tab, setTab] = useState<Tab>("dashboard");
  const [navCtx, setNavCtx] = useState<NavigateContext>({});
  const [navSeq, setNavSeq] = useState(0);
  const [dashboard, setDashboard] = useState<DashboardData | null>(null);
  const [subjects, setSubjects] = useState<SubjectSummary[]>([]);

  const refreshAll = useCallback(() => {
    api.getDashboard().then(setDashboard).catch(console.error);
    api.getSubjects().then(setSubjects).catch(console.error);
  }, []);

  useEffect(() => {
    refreshAll();
  }, [refreshAll]);

  const navigate = (nextTab: Tab, ctx?: string | NavigateContext) => {
    if (typeof ctx === "string") {
      setNavCtx({ slug: ctx });
    } else {
      setNavCtx(ctx ?? {});
    }
    setNavSeq((n) => n + 1);
    setTab(nextTab);
  };

  const topicPct =
    dashboard && dashboard.total_topics > 0
      ? Math.round((dashboard.completed_topics / dashboard.total_topics) * 100)
      : 0;
  const wrongCount = dashboard?.wrong_question_count ?? 0;

  const navItems: { id: Tab; label: string; icon: typeof LayoutDashboard; badge?: number }[] = [
    { id: "dashboard", label: "Visão Geral", icon: LayoutDashboard },
    { id: "subjects", label: "Matérias & Playlist", icon: BookOpen },
    { id: "questions", label: "Questões", icon: HelpCircle, badge: wrongCount > 0 ? wrongCount : undefined },
    { id: "simulado", label: "Simulado", icon: Timer },
    { id: "fgv", label: "Padrão FGV", icon: Compass },
    { id: "status", label: "Status Concurso", icon: Radio },
  ];

  return (
    <div className="min-h-screen bg-zinc-50 flex flex-col md:flex-row">
      <aside className="w-full md:w-64 border-b md:border-b-0 md:border-r border-zinc-200 bg-white shrink-0 flex flex-col">
        <div className="p-4 border-b border-zinc-100 flex items-center gap-2.5">
          <div className="h-8 w-8 rounded-lg bg-zinc-900 text-white flex items-center justify-center">
            <Landmark className="h-4 w-4" />
          </div>
          <div>
            <p className="text-sm font-semibold text-zinc-900 leading-none">BACEN Prep</p>
            <p className="text-[11px] text-zinc-500 mt-0.5">Auditor TI • FGV</p>
          </div>
        </div>
        <nav className="p-2 flex md:flex-col gap-1 overflow-x-auto flex-1">
          {navItems.map((item) => {
            const Icon = item.icon;
            const active = tab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => navigate(item.id)}
                className={`flex items-center justify-between gap-2 rounded-lg px-3 py-2 text-xs font-medium whitespace-nowrap transition ${
                  active ? "bg-zinc-900 text-white" : "text-zinc-600 hover:bg-zinc-100 hover:text-zinc-900"
                }`}
              >
                <span className="flex items-center gap-2.5">
                  <Icon className="h-4 w-4 shrink-0" />
                  {item.label}
                </span>
                {item.badge !== undefined && (
                  <span
                    className={`rounded-full px-1.5 py-0.5 text-[10px] font-semibold ${
                      active ? "bg-rose-500 text-white" : "bg-rose-50 text-rose-700 border border-rose-200"
                    }`}
                    title="Questões pendentes no Caderno de Erros"
                  >
                    {item.badge}
                  </span>
                )}
              </button>
            );
          })}
        </nav>

        <div className="hidden md:block p-3 border-t border-zinc-100 space-y-2.5">
          <div className="rounded-lg bg-zinc-50 border border-zinc-200/80 p-3 space-y-1.5">
            <div className="flex items-center justify-between text-[11px]">
              <span className="font-medium text-zinc-600">Progresso do Edital</span>
              <span className="font-semibold text-zinc-900">{topicPct}%</span>
            </div>
            <div className="h-1.5 w-full rounded-full bg-zinc-200 overflow-hidden">
              <div
                className="h-full rounded-full bg-emerald-600 transition-all"
                style={{ width: `${topicPct}%` }}
              />
            </div>
            <p className="text-[10px] text-zinc-500">
              {dashboard?.completed_topics ?? 0} de {dashboard?.total_topics ?? 0} tópicos concluídos
            </p>
          </div>

          {wrongCount > 0 && (
            <button
              onClick={() => navigate("questions", { status: "wrong" })}
              className="w-full flex items-center justify-between rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 text-left text-[11px] font-medium text-rose-800 hover:bg-rose-100 transition"
            >
              <span className="flex items-center gap-1.5">
                <AlertCircle className="h-3.5 w-3.5 shrink-0 text-rose-600" />
                Caderno de Erros
              </span>
              <span className="font-semibold">{wrongCount}</span>
            </button>
          )}
        </div>
      </aside>

      <main className="flex-1 p-4 sm:p-6 lg:p-8 max-w-6xl w-full mx-auto">
        {tab === "dashboard" && <Dashboard data={dashboard} subjects={subjects} onNavigate={navigate} />}
        {tab === "subjects" && (
          <SubjectsView
            subjects={subjects}
            initialSlug={navCtx.slug}
            onProgressChange={refreshAll}
            onNavigate={navigate}
          />
        )}
        {tab === "questions" && (
          <QuestionsView
            key={`questions-${navSeq}`}
            subjects={subjects}
            initialContext={navCtx}
            onAnswered={refreshAll}
          />
        )}
        {tab === "simulado" && (
          <SimuladoView
            key={`simulado-${navSeq}`}
            subjects={subjects}
            initialContext={navCtx}
            wrongQuestionCount={wrongCount}
            onFinished={refreshAll}
          />
        )}
        {tab === "fgv" && <FgvPatternView subjects={subjects} onNavigate={navigate} />}
        {tab === "status" && <ConcursoStatusView />}
      </main>
    </div>
  );
}
