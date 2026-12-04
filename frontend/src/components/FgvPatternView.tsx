export function FgvPatternView() {
  const cards = [
    {
      title: "1. Língua Portuguesa (20–25% da prova)",
      points: [
        "Foge da decoreba gramatical pura: cobra interpretação profunda, pressupostos, ironia e ambiguidade.",
        "Reescrita de frases mantendo sentido original e correção (atenção a conectivos concessivos: embora, conquanto, posto que).",
        "Diferenciação fina entre adjunto adnominal vs complemento nominal e semântica de preposições.",
      ],
    },
    {
      title: "2. Tecnologia da Informação — Auditor (TI)",
      points: [
        "Enunciados contextualizados com cenários reais de órgãos públicos (Tribunais de Contas, Fiscos, Bancos).",
        "Engenharia de Software: Scrum Guide 2020 literal, Design Patterns GoF, Microsserviços, DevOps/CI-CD e Análise de Pontos de Função.",
        "Banco de Dados & Segurança: SQL (JOINs, GROUP BY/HAVING, Views vs Materialized Views), Tríade CIA, RBAC, Logs de auditoria e OWASP Top 10.",
      ],
    },
    {
      title: "3. Direito Administrativo & Legislação",
      points: [
        "Casos concretos com personagens ('João, servidor público...'). Leia o comando final da questão antes do textão.",
        "Forte cobrança de jurisprudência recente (STF/STJ), Lei 14.133/2021 (Licitações) e LGPD (Controlador vs Operador vs Encarregado).",
      ],
    },
    {
      title: "4. Foco Específico BACEN (SFN & Regulação)",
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
        {cards.map((c) => (
          <div key={c.title} className="rounded-xl border border-zinc-200 bg-white p-5 space-y-3">
            <h2 className="text-sm font-semibold text-zinc-900">{c.title}</h2>
            <ul className="space-y-2 text-xs leading-relaxed text-zinc-600 list-disc pl-4">
              {c.points.map((p, i) => (
                <li key={i}>{p}</li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  );
}
