import type { NavigateContext, SubjectSummary } from "../types";
import { ArrowRight } from "lucide-react";

interface Props {
  subjects?: SubjectSummary[];
  onNavigate?: (tab: "questions", ctx?: NavigateContext) => void;
}

export function FgvPatternView({ subjects = [], onNavigate }: Props) {
  const findSubjectId = (keywords: string[]) => {
    const match = subjects.find((s) =>
      keywords.some((kw) => s.name.toLowerCase().includes(kw.toLowerCase()))
    );
    return match?.id;
  };

  const cards = [
    {
      title: "1. Língua Portuguesa (20–25% da prova)",
      keywords: ["portugu"],
      points: [
        "Foge da decoreba gramatical pura: cobra interpretação profunda, pressupostos, ironia e ambiguidade.",
        "Reescrita de frases mantendo sentido original e correção (atenção a conectivos concessivos: embora, conquanto, posto que).",
        "Diferenciação fina entre adjunto adnominal vs complemento nominal e semântica de preposições.",
      ],
    },
    {
      title: "2. Tecnologia da Informação — Auditor (TI)",
      keywords: ["engenharia de software", "banco de dados", "segurança", "arquitetura"],
      points: [
        "Enunciados contextualizados com cenários reais de órgãos públicos (Tribunais de Contas, Fiscos, Bancos).",
        "Engenharia de Software: Scrum Guide 2020 literal, Design Patterns GoF, Microsserviços, DevOps/CI-CD e Análise de Pontos de Função.",
        "Banco de Dados & Segurança: SQL (JOINs, GROUP BY/HAVING, Views vs Materialized Views), Tríade CIA, RBAC, Logs de auditoria e OWASP Top 10.",
      ],
    },
    {
      title: "3. Direito Administrativo & Legislação",
      keywords: ["administrativo", "constitucional", "direito"],
      points: [
        "Casos concretos com personagens ('João, servidor público...'). Leia o comando final da questão antes do textão.",
        "Forte cobrança de jurisprudência recente (STF/STJ), Lei 14.133/2021 (Licitações) e LGPD (Controlador vs Operador vs Encarregado).",
      ],
    },
    {
      title: "4. Foco Específico BACEN (SFN & Regulação)",
      keywords: ["sistema financeiro", "economia", "regulação", "macroeconomia"],
      points: [
        "Diferença precisa entre CMN (normatiza e define meta de inflação), Copom (define meta da Selic) e BACEN (executa open market, compulsório e redesconto).",
        "LC nº 179/2021 (Autonomia do BCB): objetivo fundamental é estabilidade de preços; secundários são estabilidade do SFN e pleno emprego.",
        "Inovações do BCB: Pix, Open Finance, Drex e Basileia III.",
      ],
    },
  ];

  return (
    <div className="space-y-5">
      <div>
        <h1 className="text-xl font-semibold text-zinc-900">Guia Estratégico — Padrão FGV + BACEN</h1>
        <p className="text-xs text-zinc-500">
          Como a Fundação Getúlio Vargas cobra cargos de Auditor e como adaptar seu estudo do edital BACEN.
        </p>
      </div>
      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        {cards.map((c) => {
          const subjectId = findSubjectId(c.keywords);
          return (
            <div key={c.title} className="rounded-xl border border-zinc-200 bg-white p-5 flex flex-col justify-between gap-4">
              <div className="space-y-3">
                <h2 className="text-sm font-semibold text-zinc-900">{c.title}</h2>
                <ul className="space-y-2 text-xs leading-relaxed text-zinc-600 list-disc pl-4">
                  {c.points.map((p, i) => (
                    <li key={i}>{p}</li>
                  ))}
                </ul>
              </div>
              {onNavigate && (
                <button
                  onClick={() => onNavigate("questions", { banca: "FGV", subjectId })}
                  className="inline-flex items-center justify-center gap-1.5 rounded-lg border border-zinc-200 bg-zinc-50 px-3 py-2 text-xs font-medium text-zinc-800 hover:bg-zinc-900 hover:text-white hover:border-zinc-900 transition"
                >
                  Treinar FGV nesta área
                  <ArrowRight className="h-3.5 w-3.5" />
                </button>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
