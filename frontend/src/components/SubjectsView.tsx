import { useEffect, useState } from "react";
import { api } from "../api";
import type { SubjectDetail, SubjectSummary } from "../types";
import { CheckCircle2, Circle, ExternalLink, FileText, PlayCircle, Search, Sparkles } from "lucide-react";

interface Props {
  subjects: SubjectSummary[];
  initialSlug?: string;
  onProgressChange: () => void;
}

export function SubjectsView({ subjects, initialSlug, onProgressChange }: Props) {
  const [cargoFilter, setCargoFilter] = useState<string>("Todos");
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
    (s) => cargoFilter === "Todos" || s.cargo_focus === cargoFilter || s.cargo_focus === "Ambos"
  );

  useEffect(() => {
    if (initialSlug) setSelectedSlug(initialSlug);
  }, [initialSlug]);

  useEffect(() => {
    if (!selectedSlug && filtered.length > 0) {
      setSelectedSlug(filtered[0].slug);
    }
  }, [filtered, selectedSlug]);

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

      <div className="grid grid-cols-1 gap-5 lg:grid-cols-12">
        <div className="lg:col-span-4 space-y-1.5">
          {filtered.map((s) => {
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
                  <span className="text-sm font-medium text-zinc-900">{s.name}</span>
                  <span className="text-xs font-medium text-zinc-500 shrink-0">{pct}%</span>
                </div>
                <div className="mt-1 flex items-center gap-2 text-[11px] text-zinc-500">
                  <span>{s.category}</span>
                  <span>•</span>
                  <span>{s.total_topics} tópicos</span>
                </div>
              </button>
            );
          })}
        </div>

        <div className="lg:col-span-8">
          {loading || !detail ? (
            <div className="rounded-xl border border-zinc-200 bg-white p-8 text-center text-sm text-zinc-500">
              Carregando trilha de estudos...
            </div>
          ) : (
            <div className="space-y-5">
              <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="rounded-full bg-zinc-100 px-2.5 py-0.5 text-xs font-medium text-zinc-700">
                    {detail.category}
                  </span>
                  <span className="rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-medium text-emerald-700">
                    Foco: {detail.cargo_focus}
                  </span>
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
                <h3 className="text-sm font-semibold text-zinc-900 mb-3">
                  Playlist Pública de Teoria, Aulas e PDFs ({detail.resources.length})
                </h3>
                <div className="space-y-2">
                  {detail.resources.map((res, idx) => (
                    <div
                      key={res.id}
                      className="flex items-start gap-3 rounded-lg border border-zinc-100 p-3 hover:bg-zinc-50/60 transition"
                    >
                      <button
                        onClick={() => handleToggleResource(res.id)}
                        className="mt-0.5 text-zinc-400 hover:text-emerald-600 shrink-0"
                        title="Marcar como estudado"
                      >
                        {res.completed ? (
                          <CheckCircle2 className="h-5 w-5 text-emerald-600" />
                        ) : (
                          <Circle className="h-5 w-5" />
                        )}
                      </button>
                      <div className="min-w-0 flex-1">
                        <div className="flex items-center gap-2 flex-wrap">
                          <span className="text-xs font-mono text-zinc-400">#{idx + 1}</span>
                          {res.resource_type === "video" ? (
                            <PlayCircle className="h-3.5 w-3.5 text-rose-600" />
                          ) : (
                            <FileText className="h-3.5 w-3.5 text-blue-600" />
                          )}
                          <a
                            href={res.url}
                            target="_blank"
                            rel="noreferrer"
                            className={`text-sm font-medium hover:underline inline-flex items-center gap-1 ${
                              res.completed ? "line-through text-zinc-400" : "text-zinc-900"
                            }`}
                          >
                            {res.title}
                            <ExternalLink className="h-3 w-3" />
                          </a>
                          <span className="rounded bg-zinc-100 px-1.5 py-0.5 text-[10px] font-medium text-zinc-600">
                            {res.provider}
                          </span>
                        </div>
                        <p className="mt-1 text-xs text-zinc-500">{res.description}</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="rounded-xl border border-zinc-200 bg-white p-5">
                <h3 className="text-sm font-semibold text-zinc-900 mb-3">
                  Ordem de Tópicos do Edital ({detail.topics.length})
                </h3>
                <div className="divide-y divide-zinc-100">
                  {detail.topics.map((t, idx) => (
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
                        <div className="flex items-start gap-2">
                          <span className="mt-0.5 inline-flex h-5 min-w-5 items-center justify-center rounded bg-zinc-100 px-1.5 text-[11px] font-mono font-semibold text-zinc-600 shrink-0">
                            {String(idx + 1).padStart(2, "0")}
                          </span>
                          <p
                            className={`text-sm font-medium leading-relaxed ${
                              t.completed ? "line-through text-zinc-400" : "text-zinc-900"
                            }`}
                          >
                            {t.title}
                          </p>
                        </div>
                        {t.subtopics.length > 0 && (
                          <ul className="ml-7 space-y-1.5 text-xs leading-relaxed text-zinc-600">
                            {t.subtopics.map((sub, i) => (
                              <li key={i} className="flex items-start gap-2">
                                <span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-zinc-300 shrink-0" />
                                <span>{sub}</span>
                              </li>
                            ))}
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
