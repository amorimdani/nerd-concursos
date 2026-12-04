import { useCallback, useEffect, useState } from "react";
import { api } from "./api";
import type { DashboardData, SubjectSummary } from "./types";
import { Dashboard } from "./components/Dashboard";
import { SubjectsView } from "./components/SubjectsView";
import { QuestionsView } from "./components/QuestionsView";
import { SimuladoView } from "./components/SimuladoView";
import { FgvPatternView } from "./components/FgvPatternView";
import { ConcursoStatusView } from "./components/ConcursoStatusView";
import { BookOpen, Compass, HelpCircle, Landmark, LayoutDashboard, Radio, Timer } from "lucide-react";

type Tab = "dashboard" | "subjects" | "questions" | "simulado" | "fgv" | "status";

export default function App() {
  const [tab, setTab] = useState<Tab>("dashboard");
  const [selectedSlug, setSelectedSlug] = useState<string | undefined>(undefined);
  const [dashboard, setDashboard] = useState<DashboardData | null>(null);
  const [subjects, setSubjects] = useState<SubjectSummary[]>([]);

  const refreshAll = useCallback(() => {
    api.getDashboard().then(setDashboard).catch(console.error);
    api.getSubjects().then(setSubjects).catch(console.error);
  }, []);

  useEffect(() => {
    refreshAll();
  }, [refreshAll]);

  const navigate = (nextTab: Tab, slug?: string) => {
    if (slug) setSelectedSlug(slug);
    setTab(nextTab);
  };

  const navItems: { id: Tab; label: string; icon: typeof LayoutDashboard }[] = [
    { id: "dashboard", label: "Visão Geral", icon: LayoutDashboard },
    { id: "subjects", label: "Matérias & Playlist", icon: BookOpen },
    { id: "questions", label: "Questões", icon: HelpCircle },
    { id: "simulado", label: "Simulado", icon: Timer },
    { id: "fgv", label: "Padrão FGV", icon: Compass },
    { id: "status", label: "Status Concurso", icon: Radio },
  ];

  return (
    <div className="min-h-screen bg-zinc-50 flex flex-col md:flex-row">
      <aside className="w-full md:w-60 border-b md:border-b-0 md:border-r border-zinc-200 bg-white shrink-0">
        <div className="p-4 border-b border-zinc-100 flex items-center gap-2.5">
          <div className="h-8 w-8 rounded-lg bg-zinc-900 text-white flex items-center justify-center">
            <Landmark className="h-4 w-4" />
          </div>
          <div>
            <p className="text-sm font-semibold text-zinc-900 leading-none">BACEN Prep</p>
            <p className="text-[11px] text-zinc-500 mt-0.5">Auditor TI • FGV</p>
          </div>
        </div>
        <nav className="p-2 flex md:flex-col gap-1 overflow-x-auto">
          {navItems.map((item) => {
            const Icon = item.icon;
            const active = tab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setTab(item.id)}
                className={`flex items-center gap-2.5 rounded-lg px-3 py-2 text-xs font-medium whitespace-nowrap transition ${
                  active ? "bg-zinc-900 text-white" : "text-zinc-600 hover:bg-zinc-100 hover:text-zinc-900"
                }`}
              >
                <Icon className="h-4 w-4 shrink-0" />
                {item.label}
              </button>
            );
          })}
        </nav>
      </aside>

      <main className="flex-1 p-4 sm:p-6 lg:p-8 max-w-6xl w-full mx-auto">
        {tab === "dashboard" && <Dashboard data={dashboard} subjects={subjects} onNavigate={navigate} />}
        {tab === "subjects" && (
          <SubjectsView subjects={subjects} initialSlug={selectedSlug} onProgressChange={refreshAll} />
        )}
        {tab === "questions" && <QuestionsView subjects={subjects} onAnswered={refreshAll} />}
        {tab === "simulado" && <SimuladoView subjects={subjects} onFinished={refreshAll} />}
        {tab === "fgv" && <FgvPatternView />}
        {tab === "status" && <ConcursoStatusView />}
      </main>
    </div>
  );
}
