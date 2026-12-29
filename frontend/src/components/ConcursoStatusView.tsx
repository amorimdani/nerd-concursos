import { useState } from "react";
import { Briefcase, Calendar, CheckCircle2, Clock, ExternalLink, FileText, Landmark, Radio, ShieldAlert } from "lucide-react";

interface TimelineItem {
  date: string;
  title: string;
  detail: string;
  status: "done" | "pending" | "alert";
}

interface SimilarExam {
  orgao: string;
  cargo: string;
  area: "Fiscal" | "Controle" | "Regulação / Econômica";
  banca: string;
  salary: string;
  vacancies: string;
  status: string;
  statusTone: "emerald" | "amber" | "zinc";
  similarity: string;
  sourceUrl: string;
  sourceLabel: string;
}

const SIMILAR_EXAMS: SimilarExam[] = [
  {
    orgao: "Receita Federal (RFB)",
    cargo: "Auditor-Fiscal (e Analista-Tributário)",
    area: "Fiscal",
    banca: "FGV (Definida)",
    salary: "~R$ 24.113 (Auditor) + Bônus",
    vacancies: "146 vagas (30 Auditor + 116 Analista)",
    status: "Autorizado (Portaria MGI nº 5.505) • Edital previsto dez/2026–jan/2027",
    statusTone: "emerald",
    similarity: "Mesma banca (FGV) • Base em Direito, Contabilidade, Estatística e TI",
    sourceUrl: "https://www.gov.br/receitafederal/pt-br",
    sourceLabel: "gov.br/receitafederal",
  },
  {
    orgao: "CGU",
    cargo: "Auditor Federal de Finanças e Controle (AFFC)",
    area: "Controle",
    banca: "Cebraspe",
    salary: "~R$ 20.000+",
    vacancies: "60 vagas + CR (inclui TI / Dados)",
    status: "Edital publicado • Inscrições encerradas em nov/2026",
    statusTone: "emerald",
    similarity: "Finanças públicas, Auditoria, AFO e TI (Ciência de Dados e Infra)",
    sourceUrl: "https://www.cebraspe.org.br/concursos/",
    sourceLabel: "cebraspe.org.br",
  },
  {
    orgao: "TCU",
    cargo: "Auditor Federal de Controle Externo",
    area: "Controle",
    banca: "A definir",
    salary: "R$ 21.000 – R$ 32.000+",
    vacancies: "~100 vagas estimadas",
    status: "Previsto no planejamento / Estudos avançados para 2027",
    statusTone: "amber",
    similarity: "Auditoria Governamental, CASP, AFO, Direito e TI",
    sourceUrl: "https://portal.tcu.gov.br/concursos/",
    sourceLabel: "portal.tcu.gov.br",
  },
  {
    orgao: "Tesouro Nacional (STN)",
    cargo: "Auditor Federal de Finanças e Controle",
    area: "Regulação / Econômica",
    banca: "A definir (última: FGV)",
    salary: "R$ 20.924 (+ auxílios > R$ 21,5 mil)",
    vacancies: "120 vagas solicitadas",
    status: "Pedido formalizado ao MGI para ciclo 2027",
    statusTone: "zinc",
    similarity: "Economia, Finanças Públicas, AFO e Contabilidade Pública",
    sourceUrl: "https://www.gov.br/tesouronacional/pt-br",
    sourceLabel: "gov.br/tesouronacional",
  },
  {
    orgao: "SEFAZ-BA",
    cargo: "Auditor Fiscal / Agente de Tributos",
    area: "Fiscal",
    banca: "Em contratação",
    salary: "Até R$ 23.000",
    vacancies: "~187 vagas previstas",
    status: "Movimentação avançada (dispensa de licitação em andamento)",
    statusTone: "amber",
    similarity: "Forte cobrança em Contabilidade, Direito e TI/Dados",
    sourceUrl: "https://www.sefaz.ba.gov.br/",
    sourceLabel: "sefaz.ba.gov.br",
  },
  {
    orgao: "TCE-RJ",
    cargo: "Auditor de Controle Externo",
    area: "Controle",
    banca: "Em escolha",
    salary: "~R$ 19.700",
    vacancies: "Previsto no orçamento",
    status: "Trâmites de escolha de banca retomados",
    statusTone: "zinc",
    similarity: "Controle Externo, AFO, Auditoria e Direito",
    sourceUrl: "https://www.tcerj.tc.br/",
    sourceLabel: "tcerj.tc.br",
  },
  {
    orgao: "ANPD",
    cargo: "Especialista em Regulação de Proteção de Dados",
    area: "Regulação / Econômica",
    banca: "Em definição",
    salary: "R$ 16.413",
    vacancies: "Em estudo",
    status: "Trâmites iniciais para definição de banca organizadora",
    statusTone: "zinc",
    similarity: "Regulação, LGPD, Segurança da Informação e Governança de Dados",
    sourceUrl: "https://www.gov.br/anpd/pt-br",
    sourceLabel: "gov.br/anpd",
  },
  {
    orgao: "SUSEP",
    cargo: "Analista Técnico",
    area: "Regulação / Econômica",
    banca: "A definir",
    salary: "R$ 18.033",
    vacancies: "~70 vagas pleiteadas",
    status: "Concurso anterior prorrogado até out/2027 • Novo pleito em análise",
    statusTone: "zinc",
    similarity: "Regulação financeira, Economia, Estatística e TI",
    sourceUrl: "https://www.gov.br/susep/pt-br",
    sourceLabel: "gov.br/susep",
  },
  {
    orgao: "CVM",
    cargo: "Inspetor / Analista",
    area: "Regulação / Econômica",
    banca: "A definir",
    salary: "R$ 20.924",
    vacancies: "No radar federal",
    status: "Reestruturação recente de quadro • No radar para novos pedidos",
    statusTone: "zinc",
    similarity: "Mercado de capitais, Economia, Contabilidade e SFN",
    sourceUrl: "https://www.gov.br/cvm/pt-br",
    sourceLabel: "gov.br/cvm",
  },
  {
    orgao: "BNDES",
    cargo: "Profissional Básico (Nível Superior)",
    area: "Regulação / Econômica",
    banca: "A definir",
    salary: "> R$ 16.000",
    vacancies: "Em estudo",
    status: "Estudos em andamento para novas seleções (nível médio e superior)",
    statusTone: "zinc",
    similarity: "Economia, Finanças, Ciência de Dados e Engenharia de Software",
    sourceUrl: "https://www.bndes.gov.br/",
    sourceLabel: "bndes.gov.br",
  },
];

const TIMELINE: TimelineItem[] = [
  {
    date: "29/12/2026",
    title: "Reta Final — Janela de Publicação do Edital",
    detail:
      "Sem publicação de edital de abertura até o momento. Mantida a janela prevista pelo Bacen até 30/12/2026 e limite legal de 6 meses da Portaria MGI nº 5.508/2026 no início de janeiro/2027.",
    status: "pending",
  },
  {
    date: "18/11/2026",
    title: "Contrato Assinado com a Banca FGV",
    detail:
      "Banco Central oficializou a contratação da Fundação Getulio Vargas (FGV Conhecimento) por dispensa de licitação no PNCP para organizar as 150 vagas de Auditor (100) e Técnico (50).",
    status: "done",
  },
  {
    date: "Out/2026",
    title: "PLV nº 12/2026 (MP nº 1.375/2026) — Nível Superior para Técnico",
    detail:
      "Câmara e Senado aprovaram alteração da escolaridade do cargo de Técnico do Bacen de nível médio para nível superior. Texto aguarda sanção ou veto presidencial.",
    status: "alert",
  },
  {
    date: "Jul/2026",
    title: "Autorização Oficial — Portaria MGI nº 5.508/2026",
    detail:
      "Autorizadas 170 vagas: 100 para Auditor (nível superior), 50 para Técnico e 20 para Procurador (trâmite próprio via AGU). Prazo legal de 6 meses aponta limite no início de janeiro/2027.",
    status: "done",
  },
];

const WATCH_ITEMS = [
  "Publicação oficial do Edital de Abertura no DOU (in.gov.br) e no portal FGV Conhecimento.",
  "Divulgação do cronograma oficial (período de inscrições, isenção de taxa e datas das provas).",
  "Definição das especialidades/áreas de conhecimento (ex.: Tecnologia da Informação, Economia/Finanças) e lotações das 100 vagas de Auditor.",
  "Sanção ou veto presidencial sobre a exigência de nível superior para Técnico (PLV nº 12/2026).",
  "Eventuais retificações ou alterações oficiais no prazo de publicação do edital.",
];

const OFFICIAL_SOURCES = [
  { label: "Banco Central — Concursos", url: "https://www.bcb.gov.br/" },
  { label: "FGV Conhecimento", url: "https://conhecimento.fgv.br/" },
  { label: "Diário Oficial da União (DOU)", url: "https://www.in.gov.br/" },
];

export function ConcursoStatusView() {
  const [areaFilter, setAreaFilter] = useState<string>("Todas");
  const filteredExams =
    areaFilter === "Todas" ? SIMILAR_EXAMS : SIMILAR_EXAMS.filter((e) => e.area === areaFilter);

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <span className="inline-flex items-center gap-1.5 rounded-full bg-amber-50 px-2.5 py-0.5 text-xs font-medium text-amber-800 border border-amber-200">
            <Radio className="h-3.5 w-3.5 text-amber-600" />
            Acompanhamento Oficial • Atualizado em 29/12/2026
          </span>
          <h1 className="mt-2 text-2xl font-semibold tracking-tight text-zinc-900">
            Status do Concurso BACEN 2026/2027
          </h1>
          <p className="text-sm text-zinc-500">
            Andamento oficial da seleção (Portaria MGI nº 5.508/2026 • Banca FGV contratada).
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Vagas Autorizadas</span>
            <Landmark className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">170 vagas</p>
          <p className="mt-1 text-xs text-zinc-500">100 Auditor • 50 Técnico • 20 Procurador</p>
        </div>

        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Banca Organizadora</span>
            <FileText className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">FGV</p>
          <p className="mt-1 text-xs text-zinc-500">Contrato assinado em 18/11/2026</p>
        </div>

        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Previsão do Edital</span>
            <Calendar className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">Até 30/12/2026</p>
          <p className="mt-1 text-xs text-zinc-500">Expectativa oficial (FAQ Bacen)</p>
        </div>

        <div className="rounded-xl border border-zinc-200 bg-white p-4">
          <div className="flex items-center justify-between text-zinc-500">
            <span className="text-xs font-medium uppercase tracking-wider">Provas Previstas</span>
            <Clock className="h-4 w-4" />
          </div>
          <p className="mt-2 text-2xl font-semibold text-zinc-900">1º Trim. / 2027</p>
          <p className="mt-1 text-xs text-zinc-500">Aplicação em todas as capitais e DF</p>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2 rounded-xl border border-zinc-200 bg-white p-5 space-y-4">
          <h2 className="text-sm font-semibold text-zinc-900">Linha do Tempo & Atualizações</h2>
          <div className="space-y-4">
            {TIMELINE.map((item) => {
              const badge =
                item.status === "done"
                  ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                  : item.status === "alert"
                    ? "bg-amber-50 text-amber-800 border-amber-200"
                    : "bg-zinc-100 text-zinc-700 border-zinc-200";
              return (
                <div key={item.title} className="rounded-lg border border-zinc-200 p-4 space-y-1.5">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="text-sm font-semibold text-zinc-900">{item.title}</span>
                    <span className={`rounded-full border px-2.5 py-0.5 text-[11px] font-medium ${badge}`}>
                      {item.date}
                    </span>
                  </div>
                  <p className="text-xs text-zinc-600 leading-relaxed">{item.detail}</p>
                </div>
              );
            })}
          </div>
        </div>

        <div className="space-y-4">
          <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
            <div className="flex items-center gap-2 text-sm font-semibold text-zinc-900">
              <ShieldAlert className="h-4 w-4 text-amber-600" />
              O que Acompanhar no Edital
            </div>
            <ul className="space-y-2.5">
              {WATCH_ITEMS.map((w) => (
                <li key={w} className="flex items-start gap-2 text-xs text-zinc-600 leading-relaxed">
                  <CheckCircle2 className="h-3.5 w-3.5 text-zinc-400 shrink-0 mt-0.5" />
                  <span>{w}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
            <h2 className="text-sm font-semibold text-zinc-900">Fontes Oficiais</h2>
            <div className="space-y-2">
              {OFFICIAL_SOURCES.map((src) => (
                <a
                  key={src.url}
                  href={src.url}
                  target="_blank"
                  rel="noreferrer"
                  className="flex items-center justify-between rounded-lg border border-zinc-200 px-3 py-2 text-xs font-medium text-zinc-700 hover:bg-zinc-50 transition"
                >
                  <span>{src.label}</span>
                  <ExternalLink className="h-3.5 w-3.5 text-zinc-400" />
                </a>
              ))}
            </div>
          </div>
        </div>
      </div>

      <div className="rounded-xl border border-zinc-200 bg-white p-5 space-y-4">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <div className="flex items-center gap-2 text-sm font-semibold text-zinc-900">
              <Briefcase className="h-4 w-4 text-emerald-700" />
              Concursos Similares (Salários ≥ R$ 15 mil)
            </div>
            <p className="text-xs text-zinc-500 mt-0.5">
              Oportunidades correlatas ao BACEN (Controle, Fiscal, Regulação e TI) para aproveitamento de estudo.
            </p>
          </div>
          <div className="flex flex-wrap gap-1.5">
            {["Todas", "Fiscal", "Controle", "Regulação / Econômica"].map((area) => (
              <button
                key={area}
                onClick={() => setAreaFilter(area)}
                className={`rounded-lg px-3 py-1.5 text-xs font-medium transition ${
                  areaFilter === area
                    ? "bg-zinc-900 text-white"
                    : "bg-zinc-100 text-zinc-600 hover:bg-zinc-200"
                }`}
              >
                {area}
              </button>
            ))}
          </div>
        </div>

        <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
          {filteredExams.map((ex) => {
            const tone =
              ex.statusTone === "emerald"
                ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                : ex.statusTone === "amber"
                  ? "bg-amber-50 text-amber-800 border-amber-200"
                  : "bg-zinc-100 text-zinc-700 border-zinc-200";
            return (
              <a
                key={ex.orgao}
                href={ex.sourceUrl}
                target="_blank"
                rel="noreferrer"
                className="group block rounded-xl border border-zinc-200 p-4 space-y-2 hover:border-zinc-400 hover:bg-zinc-50/50 transition"
              >
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <h3 className="text-sm font-semibold text-zinc-900 group-hover:underline inline-flex items-center gap-1.5">
                      {ex.orgao}
                      <ExternalLink className="h-3 w-3 text-zinc-400 group-hover:text-zinc-700" />
                    </h3>
                    <p className="text-xs text-zinc-500">{ex.cargo}</p>
                  </div>
                  <span className="shrink-0 rounded-full bg-emerald-50 border border-emerald-200 px-2.5 py-0.5 text-[11px] font-semibold text-emerald-800">
                    {ex.salary}
                  </span>
                </div>
                <div className="flex flex-wrap gap-2 text-[11px] text-zinc-600">
                  <span className="rounded bg-zinc-100 px-2 py-0.5 font-medium">{ex.area}</span>
                  <span className="rounded bg-zinc-100 px-2 py-0.5">Banca: {ex.banca}</span>
                  <span className="rounded bg-zinc-100 px-2 py-0.5">{ex.vacancies}</span>
                </div>
                <div className={`rounded-lg border px-2.5 py-1.5 text-xs font-medium ${tone}`}>
                  {ex.status}
                </div>
                <div className="flex items-center justify-between gap-2 text-[11px] text-zinc-500">
                  <span>
                    <span className="font-medium text-zinc-700">Afinidade c/ BACEN:</span> {ex.similarity}
                  </span>
                  <span className="shrink-0 text-zinc-400 group-hover:text-zinc-700 font-medium">
                    {ex.sourceLabel} ↗
                  </span>
                </div>
              </a>
            );
          })}
        </div>
      </div>
    </div>
  );
}
