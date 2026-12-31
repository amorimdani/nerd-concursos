import { useEffect, useState } from "react";
import { api } from "../api";
import type { NavigateContext, SubjectDetail, SubjectSummary } from "../types";
import { BookOpen, CheckCircle2, Circle, ClipboardCheck, ExternalLink, FileText, GraduationCap, HelpCircle, PlayCircle, Search, Sparkles, Timer } from "lucide-react";

const CATEGORY_ORDER = [
  "Conhecimentos Básicos",
  "Auditoria, Economia & Controle",
  "Específicos TI",
];

const RESOURCE_STYLE: Record<string, { label: string; badgeClass: string; icon: typeof PlayCircle }> = {
  video: { label: "Videoaula", badgeClass: "bg-rose-50 text-rose-700 border-rose-200", icon: PlayCircle },
  pdf: { label: "Base Oficial", badgeClass: "bg-blue-50 text-blue-700 border-blue-200", icon: FileText },
  artigo: { label: "Doc / Guia", badgeClass: "bg-amber-50 text-amber-700 border-amber-200", icon: BookOpen },
  curso: { label: "Curso", badgeClass: "bg-violet-50 text-violet-700 border-violet-200", icon: GraduationCap },
  provas: { label: "Provas FGV", badgeClass: "bg-emerald-50 text-emerald-700 border-emerald-200", icon: ClipboardCheck },
};

interface Props {
  subjects: SubjectSummary[];
  initialSlug?: string;
  onProgressChange: () => void;
  onNavigate?: (tab: "questions" | "simulado", ctx?: NavigateContext) => void;
}

export function SubjectsView({ subjects, initialSlug, onProgressChange, onNavigate }: Props) {
  const [cargoFilter, setCargoFilter] = useState<string>("Todos");
  const [categoryFilter, setCategoryFilter] = useState<string>("Todas");
  const [topicFilter, setTopicFilter] = useState<"all" | "pending" | "done">("all");
  const [selectedSlug, setSelectedSlug] = useState<string>(initialSlug || subjects[0]?.slug || "");
  const [detail, setDetail] = useState<SubjectDetail | null>(null);
  const [loading, setLoading] = useState(false);
  const [searchQuery, setSearchQuery] = useState("");
  const [searchResults, setSearchResults] = useState<
    { subject_slug: string; subject_name: string; topic_id: number; topic_title: string; matching_subtopics: string[] }[]
  >([]);

  useEffect(() => {
    const q = searchQuery.trim();
    if (q.length < 2) {
      setSearchResults([]);
      return;
    }
    const timer = setTimeout(() => {
      api.searchTopics(q).then(setSearchResults).catch(console.error);
    }, 200);
    return () => clearTimeout(timer);
  }, [searchQuery]);

  const filtered = subjects.filter(
    (s) =>
      (cargoFilter === "Todos" || s.cargo_focus === cargoFilter || s.cargo_focus === "Ambos") &&
      (categoryFilter === "Todas" || s.category === categoryFilter)
  );

  useEffect(() => {
    if (initialSlug) setSelectedSlug(initialSlug);
  }, [initialSlug]);

  useEffect(() => {
    if (filtered.length > 0 && (!selectedSlug || !filtered.some((s) => s.slug === selectedSlug))) {
      setSelectedSlug(filtered[0].slug);
    }
  }, [filtered, selectedSlug]);

  const groupedSubjects = CATEGORY_ORDER.map((cat) => ({
    category: cat,
    items: filtered.filter((s) => s.category === cat),
  })).filter((g) => g.items.length > 0);

  useEffect(() => {
    if (!selectedSlug) return;
    setLoading(true);
    api
      .getSubject(selectedSlug)
      .then(setDetail)
      .finally(() => setLoading(false));
  }, [selectedSlug]);

  const handleToggleTopic = async (topicId: number) => {
    const updated = await api.toggleTopic(topicId);
    setDetail((prev) =>
      prev
        ? {
            ...prev,
            topics: prev.topics.map((t) => (t.id === topicId ? updated : t)),
          }
        : null
    );
    onProgressChange();
  };

  const handleToggleResource = async (resId: number) => {
    const updated = await api.toggleResource(resId);
    setDetail((prev) =>
      prev
        ? {
            ...prev,
            resources: prev.resources.map((r) => (r.id === resId ? updated : r)),
          }
        : null
    );
    onProgressChange();
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-xl font-semibold text-zinc-900">Matérias & Playlist Ordenada</h1>
          <p className="text-xs text-zinc-500">
            Edital verticalizado (base local + PCI Concursos + Gran + fontes públicas oficiais).
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <div className="relative">
            <Search className="h-3.5 w-3.5 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Buscar tema (ex: GraphQL, Scrum...)"
              className="rounded-lg border border-zinc-200 bg-white pl-8 pr-3 py-1.5 text-xs text-zinc-800 placeholder:text-zinc-400 w-64 focus:outline-none focus:border-zinc-400"
            />
          </div>
          <div className="inline-flex rounded-lg border border-zinc-200 bg-white p-1">
            {["Auditor TI", "Auditor Geral", "Todos"].map((c) => (
              <button
                key={c}
                onClick={() => setCargoFilter(c)}
                className={`rounded-md px-3 py-1 text-xs font-medium transition ${
                  cargoFilter === c ? "bg-zinc-900 text-white" : "text-zinc-600 hover:text-zinc-900"
                }`}
              >
                {c}
              </button>
            ))}
          </div>
        </div>
      </div>

      <div className="flex flex-wrap items-center gap-1.5">
        {["Todas", ...CATEGORY_ORDER].map((cat) => (
          <button
            key={cat}
            onClick={() => setCategoryFilter(cat)}
            className={`rounded-full border px-3 py-1 text-xs font-medium transition ${
              categoryFilter === cat
                ? "border-zinc-900 bg-zinc-900 text-white"
                : "border-zinc-200 bg-white text-zinc-600 hover:border-zinc-300 hover:text-zinc-900"
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      {searchResults.length > 0 && (
        <div className="rounded-xl border border-zinc-200 bg-white p-4 space-y-2">
          <p className="text-xs font-semibold text-zinc-700">
            Resultados para "{searchQuery}" ({searchResults.length})
          </p>
          <div className="divide-y divide-zinc-100 max-h-60 overflow-y-auto">
            {searchResults.map((r) => (
              <button
                key={r.topic_id}
                onClick={() => {
                  setSelectedSlug(r.subject_slug);
                  setSearchQuery("");
                }}
                className="w-full py-2 text-left hover:bg-zinc-50 px-2 rounded transition"
              >
                <p className="text-xs font-semibold text-emerald-700">{r.subject_name}</p>
                <p className="text-xs text-zinc-900">{r.topic_title}</p>
                {r.matching_subtopics.length > 0 && (
                  <p className="text-[11px] text-zinc-500 truncate">{r.matching_subtopics.join(" • ")}</p>
                )}
              </button>
            ))}
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 gap-5 lg:grid-cols-12 items-start">
        <div className="lg:col-span-4 space-y-4 lg:sticky lg:top-4 lg:max-h-[calc(100vh-8rem)] lg:overflow-y-auto pr-1">
          {groupedSubjects.map((group) => (
            <div key={group.category} className="space-y-1.5">
              <div className="flex items-center justify-between px-1">
                <span className="text-[11px] font-semibold uppercase tracking-wider text-zinc-500">
                  {group.category}
                </span>
                <span className="text-[11px] text-zinc-400">{group.items.length}</span>
              </div>
              {group.items.map((s) => {
                const pct = s.total_topics ? Math.round((s.completed_topics / s.total_topics) * 100) : 0;
                const active = s.slug === selectedSlug;
                return (
                  <button
                    key={s.id}
                    onClick={() => setSelectedSlug(s.slug)}
                    className={`w-full rounded-xl border p-3 text-left transition ${
                      active
                        ? "border-zinc-900 bg-white shadow-xs"
                        : "border-zinc-200 bg-white/70 hover:bg-white"
                    }`}
                  >
                    <div className="flex items-start justify-between gap-2">
                      <span className="text-sm font-medium text-zinc-900">
                        <span className="mr-1.5 font-mono text-xs text-zinc-400">
                          {String(s.order_index).padStart(2, "0")}
                        </span>
                        {s.name}
                      </span>
                      <span className="text-xs font-medium text-zinc-500 shrink-0">{pct}%</span>
                    </div>
                    <div className="mt-1.5 flex items-center justify-between gap-2 text-[11px] text-zinc-500">
                      <div className="flex items-center gap-1.5">
                        {s.weight_priority === 3 && (
                          <span className="rounded bg-rose-50 px-1.5 py-0.5 text-[10px] font-semibold text-rose-700">
                            Crítica
                          </span>
                        )}
                        <span>{s.cargo_focus}</span>
                        <span>•</span>
                        <span>{s.total_topics} tópicos</span>
                      </div>
                      <span>{s.completed_resources}/{s.total_resources} trilha</span>
                    </div>
                    <div className="mt-2 h-1 w-full overflow-hidden rounded-full bg-zinc-100">
                      <div
                        className="h-full rounded-full bg-emerald-600 transition-all"
                        style={{ width: `${pct}%` }}
                      />
                    </div>
                  </button>
                );
              })}
            </div>
          ))}
        </div>

        <div className="lg:col-span-8">
          {loading || !detail ? (
            <div className="rounded-xl border border-zinc-200 bg-white p-8 text-center text-sm text-zinc-500">
              Carregando trilha de estudos...
            </div>
          ) : (
            <div className="space-y-5">
              <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="rounded-full bg-zinc-100 px-2.5 py-0.5 text-xs font-medium text-zinc-700">
                      {detail.category}
                    </span>
                    <span className="rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-medium text-emerald-700">
                      Foco: {detail.cargo_focus}
                    </span>
                  </div>
                  {onNavigate && detail.question_count > 0 && (
                    <div className="flex flex-wrap gap-2">
                      <button
                        onClick={() => onNavigate("questions", { subjectId: detail.id })}
                        className="inline-flex items-center gap-1.5 rounded-lg border border-zinc-200 bg-white px-3 py-1.5 text-xs font-medium text-zinc-800 hover:bg-zinc-50 transition"
                      >
                        <HelpCircle className="h-3.5 w-3.5 text-zinc-500" />
                        Treinar Questões ({detail.question_count})
                      </button>
                      <button
                        onClick={() => onNavigate("simulado", { subjectId: detail.id })}
                        className="inline-flex items-center gap-1.5 rounded-lg bg-zinc-900 px-3 py-1.5 text-xs font-medium text-white hover:bg-zinc-800 transition"
                      >
                        <Timer className="h-3.5 w-3.5" />
                        Simulado da Matéria
                      </button>
                    </div>
                  )}
                </div>
                <h2 className="text-lg font-semibold text-zinc-900">{detail.name}</h2>
                <p className="text-sm text-zinc-600">{detail.description}</p>
                {detail.fgv_notes && (
                  <div className="rounded-lg border border-amber-200 bg-amber-50/70 p-3 text-xs text-amber-900 flex gap-2">
                    <Sparkles className="h-4 w-4 shrink-0 text-amber-600 mt-0.5" />
                    <div>
                      <span className="font-semibold">Raio-X FGV: </span>
                      {detail.fgv_notes}
                    </div>
                  </div>
                )}
              </div>

              <div className="rounded-xl border border-zinc-200 bg-white p-5">
                <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <h3 className="text-sm font-semibold text-zinc-900">
                      Trilha Padrão de Estudos ({detail.resources.filter((r) => r.completed).length}/{detail.resources.length} concluídos)
                    </h3>
                    <p className="text-[11px] text-zinc-500">Siga na ordem: Videoaula → Base Oficial → Aprofundamento → Prática FGV</p>
                  </div>
                </div>
                <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
                  {detail.resources.map((res, idx) => {
                    const style = RESOURCE_STYLE[res.resource_type] ?? RESOURCE_STYLE.artigo;
                    const Icon = style.icon;
                    return (
                      <div
                        key={res.id}
                        className={`flex flex-col justify-between rounded-xl border p-3.5 transition ${
                          res.completed
                            ? "border-emerald-200 bg-emerald-50/30"
                            : "border-zinc-200 bg-zinc-50/40 hover:bg-white hover:border-zinc-300"
                        }`}
                      >
                        <div className="space-y-2">
                          <div className="flex items-center justify-between gap-2">
                            <div className="flex items-center gap-1.5">
                              <span className="rounded bg-zinc-900 px-1.5 py-0.5 font-mono text-[10px] font-semibold text-white">
                                ETAPA {String(idx + 1).padStart(2, "0")}
                              </span>
                              <span className={`inline-flex items-center gap-1 rounded border px-1.5 py-0.5 text-[10px] font-semibold ${style.badgeClass}`}>
                                <Icon className="h-3 w-3" />
                                {style.label}
                              </span>
                            </div>
                            <button
                              onClick={() => handleToggleResource(res.id)}
                              className="text-zinc-400 hover:text-emerald-600 shrink-0"
                              title={res.completed ? "Desmarcar etapa" : "Marcar etapa como concluída"}
                            >
                              {res.completed ? (
                                <CheckCircle2 className="h-5 w-5 text-emerald-600" />
                              ) : (
                                <Circle className="h-5 w-5" />
                              )}
                            </button>
                          </div>
                          <p className={`text-sm font-semibold leading-snug ${res.completed ? "line-through text-zinc-400" : "text-zinc-900"}`}>
                            {res.title}
                          </p>
                          <p className="text-xs leading-relaxed text-zinc-500">{res.description}</p>
                        </div>
                        <div className="mt-3 flex items-center justify-between border-t border-zinc-200/70 pt-2.5">
                          <span className="rounded bg-white border border-zinc-200 px-2 py-0.5 text-[10px] font-medium text-zinc-600">
                            {res.provider}
                          </span>
                          <a
                            href={res.url}
                            target="_blank"
                            rel="noreferrer"
                            className="inline-flex items-center gap-1 text-xs font-semibold text-zinc-900 hover:text-emerald-700"
                          >
                            Abrir material
                            <ExternalLink className="h-3 w-3" />
                          </a>
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>

              <div className="rounded-xl border border-zinc-200 bg-white p-5">
                <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
                  <h3 className="text-sm font-semibold text-zinc-900">
                    Ordem de Tópicos do Edital ({detail.topics.filter((t) => t.completed).length}/{detail.topics.length})
                  </h3>
                  <div className="inline-flex rounded-lg border border-zinc-200 bg-zinc-50 p-0.5">
                    {([
                      ["all", "Todos"],
                      ["pending", "Pendentes"],
                      ["done", "Concluídos"],
                    ] as const).map(([key, label]) => (
                      <button
                        key={key}
                        onClick={() => setTopicFilter(key)}
                        className={`rounded-md px-2.5 py-1 text-[11px] font-medium transition ${
                          topicFilter === key ? "bg-white text-zinc-900 shadow-xs" : "text-zinc-500 hover:text-zinc-900"
                        }`}
                      >
                        {label}
                      </button>
                    ))}
                  </div>
                </div>
                <div className="divide-y divide-zinc-100">
                  {detail.topics
                    .filter((t) => (topicFilter === "pending" ? !t.completed : topicFilter === "done" ? t.completed : true))
                    .map((t, idx) => (
                    <div key={t.id} className="py-4 flex items-start gap-3">
                      <button
                        onClick={() => handleToggleTopic(t.id)}
                        className="mt-0.5 text-zinc-400 hover:text-emerald-600 shrink-0"
                      >
                        {t.completed ? (
                          <CheckCircle2 className="h-5 w-5 text-emerald-600" />
                        ) : (
                          <Circle className="h-5 w-5" />
                        )}
                      </button>
                      <div className="min-w-0 flex-1 space-y-2">
                        <div className="flex flex-wrap items-start gap-2">
                          <span className="mt-0.5 inline-flex h-5 min-w-5 items-center justify-center rounded bg-zinc-100 px-1.5 text-[11px] font-mono font-semibold text-zinc-600 shrink-0">
                            {String(idx + 1).padStart(2, "0")}
                          </span>
                          <p
                            className={`text-sm font-medium leading-relaxed flex-1 ${
                              t.completed ? "line-through text-zinc-400" : "text-zinc-900"
                            }`}
                          >
                            {t.title}
                          </p>
                          {t.source_tag && t.source_tag !== "Edital BACEN" && (
                            <span className="rounded-full bg-indigo-50 px-2 py-0.5 text-[10px] font-semibold text-indigo-700 shrink-0">
                              {t.source_tag}
                            </span>
                          )}
                          {onNavigate && detail.question_count > 0 && (
                            <button
                              onClick={() => onNavigate("questions", { subjectId: detail.id, topicId: t.id })}
                              className="rounded-md border border-zinc-200 bg-zinc-50 px-2 py-0.5 text-[10px] font-semibold text-zinc-700 hover:bg-zinc-900 hover:text-white hover:border-zinc-900 transition shrink-0"
                            >
                              Praticar
                            </button>
                          )}
                        </div>
                        {t.topic_links && t.topic_links.length > 0 && (
                          <div className="ml-7 flex flex-wrap items-center gap-1.5">
                            {t.topic_links.map((lnk, li) => (
                              <a
                                key={li}
                                href={lnk.url}
                                target="_blank"
                                rel="noreferrer"
                                title={lnk.title}
                                className={`inline-flex items-center gap-1 rounded-md border px-2 py-0.5 text-[10px] font-medium transition ${
                                  lnk.kind === "busca"
                                    ? "border-zinc-200 bg-white text-zinc-500 hover:border-zinc-400 hover:text-zinc-900"
                                    : lnk.kind === "lei"
                                    ? "border-blue-200 bg-blue-50 text-blue-700 hover:bg-blue-100"
                                    : lnk.kind === "doc"
                                    ? "border-emerald-200 bg-emerald-50 text-emerald-700 hover:bg-emerald-100"
                                    : "border-amber-200 bg-amber-50 text-amber-700 hover:bg-amber-100"
                                }`}
                              >
                                <ExternalLink className="h-2.5 w-2.5 shrink-0" />
                                <span>{lnk.source}</span>
                              </a>
                            ))}
                          </div>
                        )}
                        {t.subtopics.length > 0 && (
                          <ul className="ml-7 space-y-2 text-xs leading-relaxed text-zinc-600">
                            {t.subtopics.map((sub, i) => {
                              const sLinks = t.subtopic_links?.[sub] ?? [];
                              return (
                                <li key={i} className="flex flex-col gap-1 sm:flex-row sm:items-start sm:justify-between sm:gap-3">
                                  <div className="flex items-start gap-2 min-w-0">
                                    <span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-zinc-300 shrink-0" />
                                    <span>{sub}</span>
                                  </div>
                                  {sLinks.length > 0 && (
                                    <div className="ml-3.5 flex flex-wrap items-center gap-1 shrink-0 sm:ml-0">
                                      {sLinks.map((lnk, li) => (
                                        <a
                                          key={li}
                                          href={lnk.url}
                                          target="_blank"
                                          rel="noreferrer"
                                          title={lnk.title}
                                          className={`inline-flex items-center gap-1 rounded border px-1.5 py-0.5 text-[10px] font-medium transition ${
                                            lnk.kind === "busca"
                                              ? "border-zinc-200 bg-white text-zinc-500 hover:border-zinc-400 hover:text-zinc-900"
                                              : lnk.kind === "lei"
                                              ? "border-blue-200 bg-blue-50 text-blue-700 hover:bg-blue-100"
                                              : lnk.kind === "doc"
                                              ? "border-emerald-200 bg-emerald-50 text-emerald-700 hover:bg-emerald-100"
                                              : "border-amber-200 bg-amber-50 text-amber-700 hover:bg-amber-100"
                                          }`}
                                        >
                                          <ExternalLink className="h-2.5 w-2.5 shrink-0" />
                                          <span>{lnk.source}</span>
                                        </a>
                                      ))}
                                    </div>
                                  )}
                                </li>
                              );
                            })}
                          </ul>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
