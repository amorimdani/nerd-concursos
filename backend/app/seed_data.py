"""Curated BACEN Auditor / Analista TI subjects, public playlists, and FGV/BACEN questions."""

SUBJECT_CATALOG = [
    # --- 1. CONHECIMENTOS BÁSICOS (1–5) ---
    {
        "slug": "lingua-portuguesa",
        "name": "Língua Portuguesa",
        "category": "Conhecimentos Básicos",
        "cargo_focus": "Ambos",
        "weight_priority": 3,
        "order_index": 1,
        "md_headers": ["## 1. Língua Portuguesa"],
        "description": "Interpretação de textos, coesão, coerência, reescrita de frases, semântica e morfossintaxe.",
        "fgv_notes": "FGV cobra ~20-25% da prova em Português. Foco pesado em interpretação, pressupostos, ambiguidade, reescrita com manutenção de sentido e semântica contextual. Evita decoreba pura de nomenclatura.",
        "resources": [
            {
                "title": "Videoaula: Português Completo para Concursos FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=portugues+fgv+concursos+gran+cursos+playlist",
                "description": "Etapa 1 (Teoria) — Aulas gratuitas focadas em interpretação, coesão e reescrita no estilo FGV.",
            },
            {
                "title": "Guia Oficial: Acordo Ortográfico e Redação Oficial (Planalto)",
                "resource_type": "pdf",
                "provider": "Planalto",
                "url": "https://www4.planalto.gov.br/centrodeestudos/assuntos/manual-de-redacao-da-presidencia-da-republica",
                "description": "Etapa 2 (Base Oficial) — Manual de Redação da Presidência da República para clareza, coesão e norma culta.",
            },
            {
                "title": "Guia de Estudo: Edital Verticalizado BACEN Auditor",
                "resource_type": "artigo",
                "provider": "Gran Cursos Blog",
                "url": "https://blog.grancursosonline.com.br/concurso-bacen/",
                "description": "Etapa 3 (Aprofundamento) — Análise de peso das disciplinas e guias gratuitos do edital BACEN.",
            },
            {
                "title": "Provas Anteriores FGV — Língua Portuguesa",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Cadernos e gabaritos oficiais da banca FGV para treinar interpretação.",
            },
        ],
    },
    {
        "slug": "raciocinio-logico-estatistica",
        "name": "Raciocínio Lógico, Matemática e Estatística",
        "category": "Conhecimentos Básicos",
        "cargo_focus": "Ambos",
        "weight_priority": 2,
        "order_index": 2,
        "md_headers": ["## 2. Raciocínio Lógico, Matemática e Estatística"],
        "description": "Lógica proposicional, diagramas lógicos, probabilidade, estatística descritiva e inferencial.",
        "fgv_notes": "FGV apresenta enunciados longos (verdades/mentiras, paradoxos, equivalências) e exige tradução rápida para tabela-verdade e probabilidade condicional.",
        "resources": [
            {
                "title": "Videoaula: Raciocínio Lógico e Estatística FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=raciocinio+logico+fgv+auditor+questoes",
                "description": "Etapa 1 (Teoria) — Resolução comentada de lógica proposicional, combinatória e estatística estilo FGV.",
            },
            {
                "title": "Material Base: Estatística Básica e Probabilidade (IBGE)",
                "resource_type": "pdf",
                "provider": "IBGE",
                "url": "https://educa.ibge.gov.br/",
                "description": "Etapa 2 (Base Oficial) — Conceitos de média, mediana, variância, desvio-padrão e amostragem.",
            },
            {
                "title": "Curso Gratuito: Estatística Descritiva e Inferencial",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Curso público certificado da Escola Virtual de Governo.",
            },
            {
                "title": "Provas Anteriores FGV — RLM e Estatística",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Provas recentes de Auditor e Analista FGV com gabarito.",
            },
        ],
    },
    {
        "slug": "direito-constitucional",
        "name": "Direito Constitucional",
        "category": "Conhecimentos Básicos",
        "cargo_focus": "Ambos",
        "weight_priority": 2,
        "order_index": 3,
        "md_headers": ["## 3. Direito Constitucional"],
        "description": "Princípios fundamentais, direitos e garantias, organização do Estado, Administração Pública e Sistema Financeiro Nacional na CF/88.",
        "fgv_notes": "FGV cobra literalidade constitucional combinada com jurisprudência do STF e casos práticos envolvendo competências da União e fiscalização.",
        "resources": [
            {
                "title": "Videoaula: Direito Constitucional FGV — Playlist Completa",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=direito+constitucional+fgv+concursos+gran",
                "description": "Etapa 1 (Teoria) — Aulas abertas focadas no padrão de cobrança da FGV.",
            },
            {
                "title": "Constituição Federal de 1988 — Texto Atualizado",
                "resource_type": "pdf",
                "provider": "Planalto",
                "url": "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm",
                "description": "Etapa 2 (Base Oficial) — Leitura obrigatória dos arts. 5º, 37-41, 70-75 e 192 (SFN).",
            },
            {
                "title": "Curso Gratuito: Direitos Fundamentais e Administração na CF/88",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Cursos gratuitos da ENAP sobre organização do Estado e controle.",
            },
            {
                "title": "Provas Anteriores FGV — Direito Constitucional",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Cadernos FGV para treinar casos práticos e jurisprudência.",
            },
        ],
    },
    {
        "slug": "direito-administrativo",
        "name": "Direito Administrativo e Legislações",
        "category": "Conhecimentos Básicos",
        "cargo_focus": "Ambos",
        "weight_priority": 2,
        "order_index": 4,
        "md_headers": ["## 4. Direito Administrativo e Legislações"],
        "description": "Organização administrativa, atos, poderes, Lei 14.133/2021, improbidade, LGPD e LAI.",
        "fgv_notes": "FGV cobra casos concretos envolvendo servidores públicos, jurisprudência recente do STF/STJ, Nova Lei de Licitações (14.133/2021) e LGPD.",
        "resources": [
            {
                "title": "Videoaula: Direito Administrativo FGV — Questões Comentadas",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=direito+administrativo+fgv+auditor+gran",
                "description": "Etapa 1 (Teoria) — Revisão de organização administrativa, poderes e licitações no padrão FGV.",
            },
            {
                "title": "Lei nº 14.133/2021 (Nova Lei de Licitações) — Planalto",
                "resource_type": "pdf",
                "provider": "Planalto",
                "url": "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm",
                "description": "Etapa 2 (Base Oficial) — Legislação oficial atualizada para leitura seca e marcação.",
            },
            {
                "title": "LGPD (Lei 13.709/2018) e LAI (Lei 12.527/2011) — Planalto",
                "resource_type": "artigo",
                "provider": "Planalto",
                "url": "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm",
                "description": "Etapa 3 (Aprofundamento) — Texto integral da LGPD, essencial para Auditor na FGV.",
            },
            {
                "title": "Provas Anteriores FGV — Direito Administrativo",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Provas FGV recentes com foco em Lei 14.133/2021 e improbidade.",
            },
        ],
    },
    {
        "slug": "prova-discursiva-atualidades",
        "name": "Prova Discursiva e Atualidades",
        "category": "Conhecimentos Básicos",
        "cargo_focus": "Ambos",
        "weight_priority": 2,
        "order_index": 5,
        "md_headers": ["## 17. Prova Discursiva e Atualidades"],
        "description": "Estruturação de dissertação e parecer técnico, atualidades econômicas e regulatórias (Pix, Drex, Open Finance, IA).",
        "fgv_notes": "A discursiva do BACEN costuma exigir domínio técnico aplicado (estudo de caso de TI ou economia/SFN) com clareza argumentativa.",
        "resources": [
            {
                "title": "Videoaula: Discursiva para Concursos FGV e BACEN",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=prova+discursiva+bacen+fgv+gran",
                "description": "Etapa 1 (Teoria) — Técnicas de redação técnica e estudo de caso para provas discursivas.",
            },
            {
                "title": "Relatórios e Notas Técnicas do Banco Central",
                "resource_type": "artigo",
                "provider": "Banco Central do Brasil",
                "url": "https://www.bcb.gov.br/publicacoes",
                "description": "Etapa 2 (Base Oficial) — Relatório de Estabilidade Financeira e Economia Bancária para repertório.",
            },
            {
                "title": "Agenda BC#: Pix, Drex, Open Finance e Sustentabilidade",
                "resource_type": "curso",
                "provider": "Banco Central do Brasil",
                "url": "https://www.bcb.gov.br/acessoinformacao/bchashtag",
                "description": "Etapa 3 (Aprofundamento) — Temas prioritários de atualidades do Sistema Financeiro Nacional.",
            },
            {
                "title": "Provas Discursivas Anteriores BACEN e FGV",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/bacen",
                "description": "Etapa 4 (Prática) — Espelhos e enunciados de provas anteriores do BACEN.",
            },
        ],
    },
    # --- 2. AUDITORIA, ECONOMIA & CONTROLE (6–10) ---
    {
        "slug": "economia-sfn",
        "name": "Economia, Finanças Públicas e SFN",
        "category": "Auditoria, Economia & Controle",
        "cargo_focus": "Ambos",
        "weight_priority": 3,
        "order_index": 6,
        "md_headers": ["## 9. Economia e Finanças Públicas (Macro e Microeconomia)"],
        "description": "Macroeconomia, Microeconomia, Sistema Financeiro Nacional (CMN, Bacen, Copom), Política Monetária e LC 179/2021.",
        "fgv_notes": "Para o BACEN, dominar competências do CMN vs Bacen vs Copom, instrumentos de política monetária (Open Market, Compulsório, Redesconto) e autonomia do BC (LC 179/2021) é obrigatório.",
        "resources": [
            {
                "title": "Videoaula: Economia e SFN para BACEN FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=economia+sistema+financeiro+nacional+bacen+fgv",
                "description": "Etapa 1 (Teoria) — Aulas públicas de Macroeconomia, Política Monetária e SFN.",
            },
            {
                "title": "LC nº 179/2021 (Autonomia do Banco Central)",
                "resource_type": "pdf",
                "provider": "Planalto",
                "url": "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp179.htm",
                "description": "Etapa 2 (Base Oficial) — Lei Complementar que define objetivos, mandato e autonomia do BACEN.",
            },
            {
                "title": "Portal Oficial BCB — Política Monetária e SFN",
                "resource_type": "artigo",
                "provider": "Banco Central do Brasil",
                "url": "https://www.bcb.gov.br/estabilidadefinanceira/sfn",
                "description": "Etapa 3 (Aprofundamento) — Estrutura do SFN, Copom, Selic, Pix e Open Finance.",
            },
            {
                "title": "Provas Anteriores BACEN (2024 e anteriores)",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/bacen",
                "description": "Etapa 4 (Prática) — Provas oficiais do Banco Central para calibrar Economia e SFN.",
            },
        ],
    },
    {
        "slug": "controle-e-auditoria",
        "name": "Controle e Auditoria (Governamental e Contábil)",
        "category": "Auditoria, Economia & Controle",
        "cargo_focus": "Auditor Geral",
        "weight_priority": 3,
        "order_index": 7,
        "md_headers": ["## 6. Controle e Auditoria (Governamental e Contábil)"],
        "description": "Controle interno e externo (TCU), NBASP/ISSAI, matriz de achados, evidências, amostragem e auditoria contábil.",
        "fgv_notes": "Disciplina central para Auditor. FGV cobra normas de auditoria (NBASP), tipos de opinião/achados, matriz de planejamento/achados e papéis de trabalho.",
        "resources": [
            {
                "title": "Videoaula: Auditoria Governamental FGV — Questões Comentadas",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=auditoria+governamental+fgv+nbasp+concursos",
                "description": "Etapa 1 (Teoria) — Aulas gratuitas sobre auditoria governamental e NBASP no padrão FGV.",
            },
            {
                "title": "Normas de Auditoria do TCU (NAT) e NBASP",
                "resource_type": "pdf",
                "provider": "TCU / IRB",
                "url": "https://portal.tcu.gov.br/",
                "description": "Etapa 2 (Base Oficial) — Manuais e normas oficiais de auditoria governamental no setor público.",
            },
            {
                "title": "Curso Gratuito: Auditoria e Controle Interno na Administração Pública",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Capacitação pública sobre matriz de riscos e achados.",
            },
            {
                "title": "Provas Anteriores FGV — Auditoria e Controle",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Provas FGV de TCU, CGU e Tribunais de Contas.",
            },
        ],
    },
    {
        "slug": "casp",
        "name": "Contabilidade Aplicada ao Setor Público (CASP)",
        "category": "Auditoria, Economia & Controle",
        "cargo_focus": "Auditor Geral",
        "weight_priority": 2,
        "order_index": 8,
        "md_headers": ["## 7. Contabilidade Aplicada ao Setor Público (CASP)"],
        "description": "MCASP, NBC TSP, PCASP, variações patrimoniais (VPA/VPD), receitas e despesas sob a ótica patrimonial e orçamentária.",
        "fgv_notes": "FGV cobra lançamentos contábeis públicos, classificação no PCASP e diferenciação entre enfoque orçamentário vs patrimonial (MCASP).",
        "resources": [
            {
                "title": "Videoaula: Contabilidade Pública (CASP) para FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=contabilidade+publica+mcasp+fgv+concursos",
                "description": "Etapa 1 (Teoria) — Aulas gratuitas de PCASP, VPA/VPD e demonstrações contábeis.",
            },
            {
                "title": "MCASP — Manual de Contabilidade Aplicada ao Setor Público",
                "resource_type": "pdf",
                "provider": "Tesouro Nacional",
                "url": "https://www.gov.br/tesouronacional/pt-br/contabilidade-e-custos/manuais/manual-de-contabilidade-aplicada-ao-setor-publico-mcasp",
                "description": "Etapa 2 (Base Oficial) — Fonte oficial da STN cobrada diretamente em provas de Auditor.",
            },
            {
                "title": "Curso Gratuito: Contabilidade Pública e PCASP",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Curso público da Escola Virtual de Governo.",
            },
            {
                "title": "Provas Anteriores FGV — Contabilidade Pública",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Cadernos FGV de Auditor e Contador Público.",
            },
        ],
    },
    {
        "slug": "afo",
        "name": "Administração Financeira e Orçamentária (AFO)",
        "category": "Auditoria, Economia & Controle",
        "cargo_focus": "Auditor Geral",
        "weight_priority": 2,
        "order_index": 9,
        "md_headers": ["## 8. Administração Financeira e Orçamentária (AFO)"],
        "description": "PPA, LDO, LOA, princípios orçamentários, créditos adicionais, estágios da receita e despesa, restos a pagar e LRF.",
        "fgv_notes": "FGV foca em créditos adicionais (suplementar, especial, extraordinário), Lei de Responsabilidade Fiscal (LC 101/2000) e estágios da despesa.",
        "resources": [
            {
                "title": "Videoaula: AFO e LRF para Concursos FGV — Playlist",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=afo+fgv+orcamento+publico+gran",
                "description": "Etapa 1 (Teoria) — Aulas públicas sobre PPA, LDO, LOA, créditos adicionais e LRF.",
            },
            {
                "title": "Lei de Responsabilidade Fiscal (LC nº 101/2000)",
                "resource_type": "pdf",
                "provider": "Planalto",
                "url": "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm",
                "description": "Etapa 2 (Base Oficial) — Texto oficial atualizado da LRF.",
            },
            {
                "title": "Curso Gratuito: Orçamento Público (PPA, LDO, LOA)",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Formação gratuita da ENAP sobre ciclo orçamentário.",
            },
            {
                "title": "Provas Anteriores FGV — AFO e Orçamento Público",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Questões FGV de concursos fiscais e de controle.",
            },
        ],
    },
    {
        "slug": "administracao-geral-publica",
        "name": "Administração Geral e Pública",
        "category": "Auditoria, Economia & Controle",
        "cargo_focus": "Auditor Geral",
        "weight_priority": 2,
        "order_index": 10,
        "md_headers": ["## 5. Administração Geral e Pública"],
        "description": "Planejamento estratégico, gestão por processos (BPM), gestão de projetos, governança pública e evolução da administração.",
        "fgv_notes": "FGV cobra aplicação prática de BSC, matriz SWOT, gestão de processos, liderança e modelos de administração pública (patrimonialista, burocrática, gerencial).",
        "resources": [
            {
                "title": "Videoaula: Administração Geral e Pública FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=administracao+geral+e+publica+fgv+concursos",
                "description": "Etapa 1 (Teoria) — Revisão de conceitos e questões comentadas da FGV.",
            },
            {
                "title": "Referencial Básico de Governança Pública (TCU)",
                "resource_type": "pdf",
                "provider": "TCU / IRB",
                "url": "https://portal.tcu.gov.br/",
                "description": "Etapa 2 (Base Oficial) — Diretrizes de governança organizacional e gestão de riscos no setor público.",
            },
            {
                "title": "Curso Gratuito: Administração Pública e Governança",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Cursos públicos da ENAP sobre gestão estratégica e processos.",
            },
            {
                "title": "Provas Anteriores FGV — Administração Geral e Pública",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Provas FGV para treinar BSC, SWOT e BPM.",
            },
        ],
    },
    # --- 3. ESPECÍFICOS TI (11–17) ---
    {
        "slug": "tecnologia-informacao-geral",
        "name": "Tecnologia da Informação (Geral / Auditor)",
        "category": "Específicos TI",
        "cargo_focus": "Ambos",
        "weight_priority": 2,
        "order_index": 11,
        "md_headers": ["## 10. Tecnologia da Informação (Geral / Auditor)"],
        "description": "Fundamentos de TI para Auditor: análise de informações, BI, governança digital, arquitetura web, DevOps e segurança básica.",
        "fgv_notes": "Cobra visão transversal de TI aplicada a auditoria e análise de dados em órgãos públicos.",
        "resources": [
            {
                "title": "Videoaula: TI Geral e Análise de Dados para Auditor FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=tecnologia+da+informacao+auditor+fgv+concursos",
                "description": "Etapa 1 (Teoria) — Fundamentos de TI, BI e segurança cobrados para todas as áreas.",
            },
            {
                "title": "Estratégia de Governo Digital (Gov.br)",
                "resource_type": "pdf",
                "provider": "Gov.br",
                "url": "https://www.gov.br/governodigital/pt-br",
                "description": "Etapa 2 (Base Oficial) — Diretrizes federais de transformação digital e dados abertos.",
            },
            {
                "title": "Curso Gratuito: Análise de Informações e TI para Auditoria",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Cursos públicos de transformação digital e governança de TIC.",
            },
            {
                "title": "Provas Anteriores FGV — TI para Área Fiscal e Controle",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Cadernos FGV de Auditor com bloco transversal de TI.",
            },
        ],
    },
    {
        "slug": "engenharia-software",
        "name": "Engenharia de Software",
        "category": "Específicos TI",
        "cargo_focus": "Auditor TI",
        "weight_priority": 3,
        "order_index": 12,
        "md_headers": ["## 12. Engenharia de Software (Analista TI)"],
        "description": "Métodos ágeis (Scrum/Kanban), Arquitetura (Microsserviços, REST, DDD), Requisitos, Testes, DevOps, CI/CD e Métricas (APF).",
        "fgv_notes": "Disciplina de maior peso para Auditor de TI. FGV mistura Scrum, DevOps (IaC, containers, pipelines), Design Patterns, APIs REST e Análise de Pontos de Função (APF) em cenários práticos.",
        "resources": [
            {
                "title": "Videoaula: Engenharia de Software para Concursos TI — FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=engenharia+de+software+fgv+concursos+ti",
                "description": "Etapa 1 (Teoria) — Aulas gratuitas sobre arquitetura, padrões de projeto, ágil e testes.",
            },
            {
                "title": "Guia do Scrum Oficial (Scrum Guide PT-BR)",
                "resource_type": "pdf",
                "provider": "Scrum.org",
                "url": "https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-PortugueseBR-2.0.pdf",
                "description": "Etapa 2 (Base Oficial) — Fonte primária para papéis, artefatos e eventos do Scrum.",
            },
            {
                "title": "Guia Arquitetura: The Twelve-Factor App & Microsserviços",
                "resource_type": "artigo",
                "provider": "12factor.net",
                "url": "https://12factor.net/pt_br/",
                "description": "Etapa 3 (Aprofundamento) — Boas práticas de aplicações cloud-native, CI/CD e stateless.",
            },
            {
                "title": "Provas Anteriores FGV — Analista e Auditor de TI",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Provas FGV de Engenharia de Software e Desenvolvimento.",
            },
        ],
    },
    {
        "slug": "seguranca-informacao",
        "name": "Segurança da Informação e Auditoria TI",
        "category": "Específicos TI",
        "cargo_focus": "Auditor TI",
        "weight_priority": 3,
        "order_index": 13,
        "md_headers": ["## 13. Segurança da Informação (Analista TI)"],
        "description": "ISO/IEC 27001/27002/27005, Criptografia, ICP-Brasil, Controle de Acesso (RBAC), OWASP Top 10, Logs e Trilhas de Auditoria.",
        "fgv_notes": "Interface direta com o cargo de Auditor. FGV troca conceitos da Tríade CIA, cobra RBAC, assinaturas digitais (não repúdio), SQL Injection/XSS e vulnerabilidades em auditoria de sistemas.",
        "resources": [
            {
                "title": "Videoaula: Segurança da Informação FGV (ISO 27001 e Criptografia)",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=seguranca+da+informacao+fgv+iso+27001+concursos",
                "description": "Etapa 1 (Teoria) — Videoaulas públicas focadas em normas ISO, RBAC, hashes e logs.",
            },
            {
                "title": "Cartilha de Segurança para Internet (CERT.br)",
                "resource_type": "pdf",
                "provider": "CERT.br / NIC.br",
                "url": "https://cartilha.cert.br/",
                "description": "Etapa 2 (Base Oficial) — Referência em português sobre ataques, criptografia e boas práticas.",
            },
            {
                "title": "OWASP Top 10 — Vulnerabilidades Web",
                "resource_type": "artigo",
                "provider": "OWASP",
                "url": "https://owasp.org/www-project-top-ten/",
                "description": "Etapa 3 (Aprofundamento) — Catálogo oficial das principais falhas de segurança web.",
            },
            {
                "title": "Provas Anteriores FGV — Segurança da Informação",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Questões FGV de Segurança, Criptografia e Auditoria de Sistemas.",
            },
        ],
    },
    {
        "slug": "bancos-de-dados",
        "name": "Bancos de Dados e BI/DW",
        "category": "Específicos TI",
        "cargo_focus": "Auditor TI",
        "weight_priority": 3,
        "order_index": 14,
        "md_headers": ["## 15. Bancos de Dados (Analista TI)"],
        "description": "Modelagem ER, Normalização, SQL avançado, Transações ACID, Data Warehouse (OLAP, Star Schema), NoSQL e Big Data.",
        "fgv_notes": "FGV cobra leitura e escrita de queries SQL complexas (JOINs, GROUP BY/HAVING, Window Functions), diferença entre View/Trigger/Procedure, formas normais e modelagem dimensional.",
        "resources": [
            {
                "title": "Videoaula: Banco de Dados, SQL e BI/DW para FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=banco+de+dados+fgv+sql+data+warehouse+concursos",
                "description": "Etapa 1 (Teoria) — Revisão de SQL, normalização, OLAP e NoSQL com foco em provas FGV.",
            },
            {
                "title": "PostgreSQL Documentation (SQL & Transactions)",
                "resource_type": "artigo",
                "provider": "PostgreSQL Official",
                "url": "https://www.postgresql.org/docs/current/sql.html",
                "description": "Etapa 2 (Base Oficial) — Referência padrão de SQL ANSI, Window Functions e MVCC/ACID.",
            },
            {
                "title": "Curso Gratuito: Modelagem de Dados e Business Intelligence",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Conceitos de DW, Star Schema, ETL e governança de dados.",
            },
            {
                "title": "Provas Anteriores FGV — Banco de Dados e SQL",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Provas FGV com foco em leitura de queries SQL e normalização.",
            },
        ],
    },
    {
        "slug": "infraestrutura-ti",
        "name": "Infraestrutura em TI e Cloud",
        "category": "Específicos TI",
        "cargo_focus": "Auditor TI",
        "weight_priority": 2,
        "order_index": 15,
        "md_headers": ["## 14. Infraestrutura em TI (Analista TI)"],
        "description": "Redes TCP/IP, DNS, HTTP/TLS, Virtualização, Containers (Docker/Kubernetes), Cloud (IaaS/PaaS/SaaS) e Linux.",
        "fgv_notes": "FGV cobra arquitetura de nuvem (responsabilidade compartilhada, SaaS/PaaS/IaaS), Kubernetes/Docker, balanceamento de carga, VLANs, DNS e protocolos seguros.",
        "resources": [
            {
                "title": "Videoaula: Redes de Computadores e Cloud para FGV",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=redes+cloud+kubernetes+concursos+fgv+ti",
                "description": "Etapa 1 (Teoria) — Playlists públicas de redes, protocolos, Docker e computação em nuvem.",
            },
            {
                "title": "Kubernetes Concepts — Documentação Oficial PT-BR",
                "resource_type": "artigo",
                "provider": "Kubernetes.io",
                "url": "https://kubernetes.io/pt-br/docs/concepts/",
                "description": "Etapa 2 (Base Oficial) — Conceitos de Pods, Services, Deployments, Ingress e alta disponibilidade.",
            },
            {
                "title": "Guia Cloud: Modelos de Serviço e Responsabilidade Compartilhada",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Fundamentos de nuvem pública no setor público.",
            },
            {
                "title": "Provas Anteriores FGV — Redes, Linux e Cloud",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Questões FGV sobre TCP/IP, DNS, TLS e containers.",
            },
        ],
    },
    {
        "slug": "ciencia-de-dados",
        "name": "Ciência de Dados e IA",
        "category": "Específicos TI",
        "cargo_focus": "Auditor TI",
        "weight_priority": 2,
        "order_index": 16,
        "md_headers": ["## 11. Ciência de Dados (Analista TI)"],
        "description": "Aprendizado de Máquina (supervisionado/não supervisionado), Métricas (Precisão, Recall, F1, ROC), Python/Pandas, Big Data e ETL.",
        "fgv_notes": "Cobra interpretação de matriz de confusão, overfitting vs underfitting, validação cruzada, algoritmos clássicos (Árvores, Random Forest, K-means) e pipelines ETL.",
        "resources": [
            {
                "title": "Videoaula: Ciência de Dados e Machine Learning para TI",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=ciencia+de+dados+concursos+ti+machine+learning",
                "description": "Etapa 1 (Teoria) — Aulas abertas sobre métricas de ML, ETL, Spark e Hadoop para concursos.",
            },
            {
                "title": "Scikit-learn User Guide (Supervised & Model Evaluation)",
                "resource_type": "artigo",
                "provider": "Scikit-learn",
                "url": "https://scikit-learn.org/stable/user_guide.html",
                "description": "Etapa 2 (Base Oficial) — Documentação clara de métricas de classificação, regressão e clusterização.",
            },
            {
                "title": "Curso Gratuito: Ciência de Dados e Inteligência Artificial",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Capacitação pública em Python, análise exploratória e IA ética.",
            },
            {
                "title": "Provas Anteriores FGV — Ciência de Dados e IA",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Questões FGV de Machine Learning, Python e Big Data.",
            },
        ],
    },
    {
        "slug": "gestao-governanca-ti",
        "name": "Gestão e Governança em TI",
        "category": "Específicos TI",
        "cargo_focus": "Auditor TI",
        "weight_priority": 2,
        "order_index": 17,
        "md_headers": ["## 16. Gestão em TI (Analista TI)"],
        "description": "COBIT 2019, ITIL 4, PMBOK, Contratações de TI (IN SGD/ME nº 94/2022) e Gestão de Riscos.",
        "fgv_notes": "Em cargos de Auditor, a FGV cobra muito ITIL 4 (práticas de serviço, gestão de incidentes vs problemas), COBIT (governança vs gestão) e IN 94/2022 (ETP, TR, fiscalização de contratos de TI).",
        "resources": [
            {
                "title": "Videoaula: Governança de TI (COBIT, ITIL 4 e IN 94/2022)",
                "resource_type": "video",
                "provider": "YouTube / Gran Cursos",
                "url": "https://www.youtube.com/results?search_query=cobit+itil+in+94+fgv+concursos+ti",
                "description": "Etapa 1 (Teoria) — Aulas públicas de COBIT 2019, ITIL 4 e contratações de TIC.",
            },
            {
                "title": "IN SGD/ME nº 94/2022 — Contratação de Soluções de TIC",
                "resource_type": "pdf",
                "provider": "Gov.br",
                "url": "https://www.gov.br/governodigital/pt-br/contratacoes-de-tic/instrucao-normativa-sgd-me-no-94-de-23-de-dezembro-de-2022",
                "description": "Etapa 2 (Base Oficial) — Norma federal obrigatória para planejamento e fiscalização de contratos de TI.",
            },
            {
                "title": "Curso Gratuito: Governança de TI (COBIT e ITIL 4)",
                "resource_type": "curso",
                "provider": "EV.G / ENAP",
                "url": "https://www.escolavirtual.gov.br/",
                "description": "Etapa 3 (Aprofundamento) — Cursos gratuitos de governança pública e gestão de serviços de TI.",
            },
            {
                "title": "Provas Anteriores FGV — Governança e Contratações de TI",
                "resource_type": "provas",
                "provider": "PCI Concursos",
                "url": "https://www.pciconcursos.com.br/provas/fgv",
                "description": "Etapa 4 (Prática) — Questões FGV sobre COBIT, ITIL e IN 94/2022.",
            },
        ],
    },
]


EXTRA_TOPICS_BY_SLUG = {
    "raciocinio-logico-estatistica": [
        {
            "title": "Estatística Inferencial, Econometria e Séries Temporais",
            "subtopics": [
                "Distribuições de probabilidade (Normal, Binomial, Poisson) e Teorema Central do Limite",
                "Testes de hipóteses (p-valor, erro tipo I e II, intervalos de confiança)",
                "Regressão linear simples e múltipla (MQO, R², pressupostos)",
                "Noções de séries temporais (tendência, sazonalidade, estacionariedade)",
            ],
            "source_tag": "Edital BACEN 2024",
        }
    ],
    "direito-administrativo": [
        {
            "title": "Ética no Serviço Público, Regime Jurídico e Legislação Institucional",
            "subtopics": [
                "Lei nº 8.112/1990 (Regime Jurídico dos Servidores Públicos Federais: provimento, deveres, PAD)",
                "Decreto nº 1.171/1994 (Código de Ética Profissional do Servidor Público Civil Federal)",
                "Código de Conduta da Alta Administração Federal",
                "Lei nº 12.813/2013 (Conflito de Interesses no exercício de cargo público)",
            ],
            "source_tag": "Edital BACEN 2024 + FGV",
        }
    ],
    "economia-sfn": [
        {
            "title": "Sistema Financeiro Nacional (SFN): CMN, BACEN, CVM e Copom",
            "subtopics": [
                "Órgãos normativos vs supervisores vs operadores",
                "Composição e atribuições do Copom (Taxa Selic)",
                "Instrumentos de Política Monetária: Open Market, Compulsório e Redesconto",
                "Lei Complementar nº 179/2021 (Autonomia do Banco Central)",
                "Inovações regulatórias: Pix, Open Finance e Drex",
            ],
            "source_tag": "Edital BACEN + Atualização SFN",
        },
        {
            "title": "Contabilidade de Instituições Financeiras (COSIF) e Finanças",
            "subtopics": [
                "Padrão COSIF (Plano Contábil das Instituições do SFN) e demonstrações bancárias",
                "Finanças corporativas: VPL, TIR, estrutura de capital e avaliação de ativos",
                "Mercado de derivativos (opções, futuros, termos e swaps) e gestão de riscos (Basileia)",
            ],
            "source_tag": "Edital BACEN 2024",
        },
    ],
    "engenharia-software": [
        {
            "title": "Padrões de Projeto (GoF/GRASP), APIs e Linguagens Modernas",
            "subtopics": [
                "Padrões GoF (Criacionais, Estruturais, Comportamentais) e princípios GRASP / SOLID",
                "APIs RESTful (idempotência, status HTTP, OpenAPI) vs GraphQL vs gRPC",
                "Controle de versão com Git (GitFlow, Trunk-Based Development)",
                "Estruturas e ecossistema Python, Java e JavaScript/TypeScript",
            ],
            "source_tag": "BACEN 2024 + FGV CVM",
        },
        {
            "title": "Distributed Ledger Technology (DLT), Blockchain e Drex",
            "subtopics": [
                "Arquitetura de DLT/Blockchain (consenso, imutabilidade, contratos inteligentes)",
                "Aplicações no Sistema Financeiro Nacional (Real Digital / Drex e tokenização)",
            ],
            "source_tag": "Edital BACEN 2024",
        },
    ],
    "seguranca-informacao": [
        {
            "title": "Auditoria de Sistemas, Logs e Conformidade Legal",
            "subtopics": [
                "Trilhas de auditoria (logs imutáveis) e rastreabilidade",
                "Controle de Acesso Baseado em Papéis (RBAC) e Privilégio Mínimo",
                "LGPD (Lei 13.709/2018) aplicada a sistemas públicos",
            ],
            "source_tag": "Padrão FGV Auditor TI",
        },
        {
            "title": "Gestão de Incidentes, Pentest e Frameworks (NIST CSF)",
            "subtopics": [
                "NIST Cybersecurity Framework (Identify, Protect, Detect, Respond, Recover)",
                "Testes de intrusão (Pentest: black/white/grey box) e análise de vulnerabilidades",
                "Resposta a incidentes, CSIRT, SIEM/SOC e segurança perimetral (WAF, IDS/IPS, Zero Trust)",
            ],
            "source_tag": "BACEN 2024 + FGV CVM/TCU",
        },
    ],
    "bancos-de-dados": [
        {
            "title": "Arquiteturas Modernas de Dados: Data Lake, Data Mesh e Lakehouse",
            "subtopics": [
                "Data Warehouse vs Data Lake vs Data Lakehouse vs Data Mesh",
                "Pipelines ETL vs ELT, ingestão em batch e streaming (Kafka)",
                "Bancos NoSQL (Chave-Valor, Documentos, Colunar, Grafos) e Teorema CAP / BASE",
            ],
            "source_tag": "Edital BACEN 2024 + FGV",
        },
        {
            "title": "Administração, Tuning de Queries e Otimização de SGBDs",
            "subtopics": [
                "Índices (B-Tree, Hash, GIN/GiST), particionamento e análise de plano de execução (EXPLAIN)",
                "Controle de concorrência (MVCC, locks, níveis de isolamento ACID) e backup/recovery",
            ],
            "source_tag": "FGV STN 2024 + CVM",
        },
    ],
    "infraestrutura-ti": [
        {
            "title": "Infraestrutura como Código (IaC), Automação e Sistemas Operacionais",
            "subtopics": [
                "IaC declarativa e imperativa (Terraform, Ansible) e imutabilidade de infraestrutura",
                "Administração Linux (processos, permissões, systemd, shell) e Windows Server / Active Directory",
                "Arquitetura de computadores, alta disponibilidade, balanceamento de carga e CDN",
            ],
            "source_tag": "BACEN 2024 + FGV STN/CVM",
        }
    ],
    "ciencia-de-dados": [
        {
            "title": "Deep Learning, PLN e Grandes Modelos de Linguagem (LLMs / IA Generativa)",
            "subtopics": [
                "Redes Neurais Artificiais, CNNs, RNNs/Transformers e Deep Learning",
                "Processamento de Linguagem Natural (PLN): embeddings, tokenização e RAG",
                "LLMs e IA Generativa aplicada ao setor público (alucinações, prompt engineering, governança de IA)",
            ],
            "source_tag": "BACEN 2024 + TCU 2025",
        },
        {
            "title": "Engenharia de Dados, Qualidade e Visualização (BI)",
            "subtopics": [
                "Aprendizado por reforço vs supervisionado vs não supervisionado",
                "Qualidade de dados (completude, consistência, linhagem) e pipelines em Python/Pandas/Spark",
                "Visualização analítica e storytelling de dados (Power BI, Tableau, KPIs)",
            ],
            "source_tag": "BACEN 2024 + CGU",
        },
    ],
    "gestao-governanca-ti": [
        {
            "title": "Governança de Dados (DAMA-DMBOK), PDTI e Transformação Digital",
            "subtopics": [
                "DAMA-DMBOK: arquitetura, qualidade, catálogo, segurança e ciclo de vida dos dados",
                "Planejamento Estratégico de TI (PETI) e Plano Diretor de TIC (PDTI)",
                "Análise de Negócio (BABOK) e Cultura Digital no setor público",
            ],
            "source_tag": "BACEN 2024 + FGV STN",
        },
        {
            "title": "Fiscalização e Contratações de TIC (Lei 14.133/2021 + Jurisprudência TCU)",
            "subtopics": [
                "Estudo Técnico Preliminar (ETP), Termo de Referência (TR) e Mapa de Riscos em TIC",
                "Métricas de remuneração (UST, Pontos de Função, SLA/ANS) e vedação ao paradoxo do lucro-incompetência",
                "Papéis da fiscalização (Gestor, Fiscal Técnico, Requisitante e Administrativo)",
            ],
            "source_tag": "FGV STN 2024 + TCU",
        },
    ],
}


QUESTIONS_BANK = [
    # --- LÍNGUA PORTUGUESA (FGV) ---
    {
        "subject_slug": "lingua-portuguesa",
        "banca": "FGV",
        "orgao": "TCE / Auditoria",
        "year": 2024,
        "cargo": "Auditor de Controle Externo",
        "difficulty": "Média",
        "statement": (
            "Leia o período: 'Embora o sistema legado apresentasse falhas intermitentes de auditoria, "
            "a equipe manteve a operação até a conclusão da migração para a nuvem.' "
            "Assinale a alternativa em que a reescrita mantém o sentido original e a correção gramatical:"
        ),
        "options": [
            {"key": "A", "text": "Como o sistema legado apresentava falhas intermitentes de auditoria, a equipe manteve a operação até concluir a migração."},
            {"key": "B", "text": "Conquanto o sistema legado apresentasse falhas intermitentes de auditoria, a equipe manteve a operação até que se concluísse a migração para a nuvem."},
            {"key": "C", "text": "Portanto o sistema legado apresentava falhas intermitentes de auditoria, a equipe manteve a operação até a conclusão da migração."},
            {"key": "D", "text": "Caso o sistema legado apresentasse falhas intermitentes de auditoria, a equipe manteria a operação até a conclusão da migração."},
            {"key": "E", "text": "À medida que o sistema legado apresentava falhas intermitentes de auditoria, a equipe manteve a operação até a conclusão da migração."},
        ],
        "correct_key": "B",
        "explanation": "'Embora' introduz oração subordinada adverbial concessiva. 'Conquanto' é conjunção concessiva equivalente e exige subjuntivo ('apresentasse'), preservando integralmente o sentido de concessão.",
        "fgv_tip": "A FGV cobra exaustivamente substituição de conectivos. Decore os pares concessivos: embora = conquanto = ainda que = posto que (+ subjuntivo).",
    },
    {
        "subject_slug": "lingua-portuguesa",
        "banca": "FGV",
        "orgao": "SEFAZ / Auditor",
        "year": 2025,
        "cargo": "Auditor Fiscal",
        "difficulty": "Difícil",
        "statement": (
            "Assinale a frase em que há ambiguidade estrutural decorrente do emprego do pronome possessivo:"
        ),
        "options": [
            {"key": "A", "text": "O diretor apresentou ao analista os novos critérios de avaliação do setor."},
            {"key": "B", "text": "O auditor conversou com o gestor sobre a sua responsabilidade no relatório final."},
            {"key": "C", "text": "Todos os servidores entregaram os documentos exigidos dentro do prazo legal."},
            {"key": "D", "text": "A comissão publicou o edital retificado no Diário Oficial da União."},
            {"key": "E", "text": "Os técnicos atualizaram o servidor de banco de dados durante a madrugada."},
        ],
        "correct_key": "B",
        "explanation": "Em 'sua responsabilidade', o pronome 'sua' pode se referir tanto à responsabilidade do auditor quanto à do gestor (ou até do interlocutor), gerando ambiguidade clássica cobrada pela FGV.",
        "fgv_tip": "Na FGV, 'seu/sua' entre dois referentes de 3ª pessoa quase sempre indica questão de ambiguidade.",
    },
    {
        "subject_slug": "lingua-portuguesa",
        "banca": "FGV",
        "orgao": "CGU / Auditor",
        "year": 2024,
        "cargo": "Auditor Federal",
        "difficulty": "Média",
        "statement": (
            "Em 'Não só a segurança dos dados, mas também a rastreabilidade das transações foi aprimorada', "
            "o termo sublinhado 'Não só ... mas também' estabelece relação semântica de:"
        ),
        "options": [
            {"key": "A", "text": "Oposição adversativa."},
            {"key": "B", "text": "Alternância excludente."},
            {"key": "C", "text": "Adição com ênfase no segundo elemento."},
            {"key": "D", "text": "Conclusão lógica."},
            {"key": "E", "text": "Explicação causal."},
        ],
        "correct_key": "C",
        "explanation": "A locução correlativa 'não só ... mas também' é aditiva e enfatiza o segundo termo ('a rastreabilidade das transações').",
        "fgv_tip": "A FGV frequentemente pergunta a nuance semântica entre 'e' (adição simples) e 'não só... mas também' (adição enfática).",
    },
    # --- RACIOCÍNIO LÓGICO E ESTATÍSTICA ---
    {
        "subject_slug": "raciocinio-logico-estatistica",
        "banca": "FGV",
        "orgao": "TCE / Auditor",
        "year": 2024,
        "cargo": "Auditor",
        "difficulty": "Média",
        "statement": (
            "Considere a proposição: 'Se o backup foi validado e o log está íntegro, então a auditoria foi aprovada.' "
            "A negação lógica dessa proposição é:"
        ),
        "options": [
            {"key": "A", "text": "Se o backup não foi validado ou o log não está íntegro, então a auditoria não foi aprovada."},
            {"key": "B", "text": "O backup foi validado e o log está íntegro, e a auditoria não foi aprovada."},
            {"key": "C", "text": "O backup não foi validado ou o log não está íntegro, ou a auditoria não foi aprovada."},
            {"key": "D", "text": "Se a auditoria não foi aprovada, então o backup não foi validado ou o log não está íntegro."},
            {"key": "E", "text": "O backup foi validado ou o log está íntegro, e a auditoria não foi aprovada."},
        ],
        "correct_key": "B",
        "explanation": "A negação da condicional (P -> Q) é (P e ~Q): mantém o antecedente ('o backup foi validado e o log está íntegro') e nega o consequente ('e a auditoria não foi aprovada').",
        "fgv_tip": "Regra do 'MA-NÉ' na FGV: MAntém a primeira E NEga a segunda. Nunca use 'Se... então' para negar uma condicional!",
    },
    {
        "subject_slug": "raciocinio-logico-estatistica",
        "banca": "FGV",
        "orgao": "Auditoria / FGV",
        "year": 2025,
        "cargo": "Auditor",
        "difficulty": "Difícil",
        "statement": (
            "Em uma amostra de 5 tempos de resposta (em ms) de uma API crítica do SFN: [10, 12, 12, 14, 22]. "
            "Assinale a alternativa que apresenta, respectivamente, a média, a mediana e a moda dessa amostra:"
        ),
        "options": [
            {"key": "A", "text": "14 ms; 12 ms; 12 ms."},
            {"key": "B", "text": "12 ms; 14 ms; 12 ms."},
            {"key": "C", "text": "14 ms; 14 ms; 12 ms."},
            {"key": "D", "text": "13 ms; 12 ms; 14 ms."},
            {"key": "E", "text": "14 ms; 12 ms; 22 ms."},
        ],
        "correct_key": "A",
        "explanation": "Média = (10+12+12+14+22)/5 = 70/5 = 14 ms. Mediana (termo central ordenado) = 12 ms. Moda (valor mais frequente) = 12 ms.",
        "fgv_tip": "Atenção à ordem pedida no enunciado ('respectivamente'). A FGV inverte as alternativas para pegar leitura apressada.",
    },
    # --- DIREITO ADMINISTRATIVO ---
    {
        "subject_slug": "direito-administrativo",
        "banca": "FGV",
        "orgao": "TCE / Controle",
        "year": 2024,
        "cargo": "Auditor",
        "difficulty": "Média",
        "statement": (
            "Uma autarquia federal, visando otimizar sua fiscalização tecnológica, criou em sua estrutura interna "
            "a 'Diretoria de Auditoria Digital', sem criação de nova pessoa jurídica. Esse fenômeno administrativo denomina-se:"
        ),
        "options": [
            {"key": "A", "text": "Descentralização por outorga."},
            {"key": "B", "text": "Descentralização por colaboração."},
            {"key": "C", "text": "Desconcentração administrativa."},
            {"key": "D", "text": "Delegação de serviço público."},
            {"key": "E", "text": "Avocação hierárquica."},
        ],
        "correct_key": "C",
        "explanation": "A criação de órgãos internos dentro da mesma pessoa jurídica, com distribuição interna de competências e relação de hierarquia, caracteriza a desconcentração.",
        "fgv_tip": "Mnemônico FGV: DesCOncentração = Cria Órgão (mesma PJ, tem hierarquia). DesCEntralização = Cria Entidade (nova PJ, sem hierarquia, apenas vinculação/tutela).",
    },
    {
        "subject_slug": "direito-administrativo",
        "banca": "FGV",
        "orgao": "Auditoria / FGV",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "Nos termos da LGPD (Lei nº 13.709/2018), o agente de tratamento que realiza o tratamento de dados "
            "pessoais em nome do controlador denomina-se:"
        ),
        "options": [
            {"key": "A", "text": "Encarregado (DPO)."},
            {"key": "B", "text": "Operador."},
            {"key": "C", "text": "Titular."},
            {"key": "D", "text": "Autoridade Nacional."},
            {"key": "E", "text": "Subcontrolador."},
        ],
        "correct_key": "B",
        "explanation": "Art. 5º, VII da LGPD: Operador é a pessoa natural ou jurídica, de direito público ou privado, que realiza o tratamento de dados pessoais em nome do controlador. Já o Encarregado (DPO) atua como canal de comunicação.",
        "fgv_tip": "FGV costuma confundir Operador (executa tratamento em nome do controlador) com Encarregado (canal de comunicação com titulares e ANPD).",
    },
    # --- ECONOMIA E SFN (BACEN) ---
    {
        "subject_slug": "economia-sfn",
        "banca": "FGV",
        "orgao": "BACEN (Padrão FGV)",
        "year": 2025,
        "cargo": "Auditor",
        "difficulty": "Média",
        "statement": (
            "No âmbito do Sistema Financeiro Nacional (SFN), assinale a alternativa correta quanto às competências "
            "do Conselho Monetário Nacional (CMN), do Banco Central do Brasil (BACEN) e do Copom:"
        ),
        "options": [
            {"key": "A", "text": "O CMN executa diretamente as operações de mercado aberto (open market) para controlar a liquidez."},
            {"key": "B", "text": "O BACEN define formalmente a meta de inflação anual (IPCA) sem participação do CMN."},
            {"key": "C", "text": "O Copom, integrado pelo Presidente e Diretores do BACEN, tem a atribuição de definir a meta da taxa Selic."},
            {"key": "D", "text": "A CVM é o órgão executor da política monetária e responsável pelo recolhimento compulsório."},
            {"key": "E", "text": "O Copom é presidido pelo Ministro da Fazenda e delibera sobre o teto da dívida pública."},
        ],
        "correct_key": "C",
        "explanation": "O CMN é órgão normativo (define diretrizes e metas de inflação). O BACEN é executor/supervisor (executa open market, compulsório, redesconto). O Copom (Presidente + Diretores do BCB) fixa a meta da taxa Selic.",
        "fgv_tip": "Pegadinha clássica de BACEN: CMN = normatiza e fixa meta de inflação; Copom = fixa meta da Selic; BCB = executa política monetária.",
    },
    {
        "subject_slug": "economia-sfn",
        "banca": "Cesgranrio",
        "orgao": "BACEN / Mercado Financeiro",
        "year": 2024,
        "cargo": "Analista / Auditor",
        "difficulty": "Média",
        "statement": (
            "Caso o Copom eleve a meta da taxa Selic para conter pressões inflacionárias, "
            "como o Banco Central atua no mercado aberto (open market) para fazer a taxa efetiva convergir para a nova meta?"
        ),
        "options": [
            {"key": "A", "text": "Comprando títulos públicos federais para injetar reservas bancárias."},
            {"key": "B", "text": "Vendendo títulos públicos federais para enxugar a liquidez do mercado."},
            {"key": "C", "text": "Reduzindo o recolhimento compulsório sobre depósitos à vista."},
            {"key": "D", "text": "Concedendo empréstimos de redesconto a juros subsidiados."},
            {"key": "E", "text": "Emitindo papel-moeda acima da meta de inflação."},
        ],
        "correct_key": "B",
        "explanation": "Para elevar os juros (política monetária contracionista), o BCB vende títulos públicos federais, retirando dinheiro/reservas dos bancos, reduzindo a liquidez e encarecendo o crédito.",
        "fgv_tip": "Vender títulos = enxuga liquidez = juros sobem. Comprar títulos = injeta liquidez = juros caem.",
    },
    {
        "subject_slug": "economia-sfn",
        "banca": "Cebraspe",
        "orgao": "BACEN",
        "year": 2024,
        "cargo": "Analista (atual Auditor)",
        "difficulty": "Média",
        "statement": (
            "Conforme a Lei Complementar nº 179/2021, o Banco Central do Brasil tem por objetivo fundamental "
            "assegurar a estabilidade de preços e, sem prejuízo desse objetivo fundamental, zelar pela estabilidade "
            "e eficiência do sistema financeiro, suavizar as flutuações do nível de atividade econômica e fomentar o pleno emprego."
        ),
        "options": [
            {"key": "C", "text": "Certo"},
            {"key": "E", "text": "Errado"},
        ],
        "correct_key": "C",
        "explanation": "Texto literal do art. 1º e parágrafo único da LC nº 179/2021 (Autonomia do Banco Central). Objetivo fundamental: estabilidade de preços. Secundários (sem prejuízo): estabilidade do SFN, suavizar flutuações e pleno emprego.",
        "fgv_tip": "Atenção à hierarquia na LC 179/2021: estabilidade de preços é o objetivo FUNDAMENTAL; os demais são secundários ('sem prejuízo').",
    },
    # --- ENGENHARIA DE SOFTWARE (FGV & BACEN) ---
    {
        "subject_slug": "engenharia-software",
        "banca": "FGV",
        "orgao": "TCU / TCE",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "No framework Scrum (Guia Scrum 2020), a responsabilidade de maximizar o valor do produto resultante "
            "do trabalho do Scrum Team e gerenciar eficazmente o Product Backlog pertence exclusivamente ao:"
        ),
        "options": [
            {"key": "A", "text": "Scrum Master."},
            {"key": "B", "text": "Product Owner."},
            {"key": "C", "text": "Tech Lead."},
            {"key": "D", "text": "Stakeholder Principal."},
            {"key": "E", "text": "Gerente de Projetos."},
        ],
        "correct_key": "B",
        "explanation": "O Product Owner é uma pessoa (não um comitê) responsável por maximizar o valor do produto e gerenciar o Product Backlog (ordenar itens, comunicar a meta do produto).",
        "fgv_tip": "FGV cobra o Scrum Guide 2020 literal: não existe 'Dev Team' (agora é 'Developers'), e o PO é sempre UMA pessoa, nunca um comitê.",
    },
    {
        "subject_slug": "engenharia-software",
        "banca": "FGV",
        "orgao": "SEFAZ / Auditor TI",
        "year": 2024,
        "cargo": "Auditor de TI",
        "difficulty": "Difícil",
        "statement": (
            "Sobre padrões de projeto (Design Patterns GoF) e arquitetura de software, um padrão estrutural que "
            "permite converter a interface de uma classe em outra interface esperada pelos clientes, possibilitando "
            "que classes com interfaces incompatíveis trabalhem juntas, é o:"
        ),
        "options": [
            {"key": "A", "text": "Singleton (Criacional)."},
            {"key": "B", "text": "Observer (Comportamental)."},
            {"key": "C", "text": "Adapter (Estrutural)."},
            {"key": "D", "text": "Strategy (Comportamental)."},
            {"key": "E", "text": "Factory Method (Criacional)."},
        ],
        "correct_key": "C",
        "explanation": "O Adapter (Wrapper) é um padrão estrutural GoF que atua como adaptador entre duas interfaces incompatíveis.",
        "fgv_tip": "Na FGV, sempre confira a categoria (Criacional, Estrutural, Comportamental) antes mesmo de ler o detalhe — muitas vezes já elimina 3 alternativas.",
    },
    {
        "subject_slug": "engenharia-software",
        "banca": "Cebraspe",
        "orgao": "BACEN",
        "year": 2024,
        "cargo": "Analista de TI (atual Auditor)",
        "difficulty": "Média",
        "statement": (
            "Em arquiteturas baseadas em microsserviços, o padrão Circuit Breaker tem como finalidade evitar "
            "falhas em cascata quando um serviço dependente apresenta indisponibilidade ou alta latência, "
            "interrompendo temporariamente as chamadas e permitindo recuperação controlada."
        ),
        "options": [
            {"key": "C", "text": "Certo"},
            {"key": "E", "text": "Errado"},
        ],
        "correct_key": "C",
        "explanation": "Correto. O padrão Circuit Breaker (estados Closed, Open e Half-Open) protege o sistema contra falhas em cascata e esgotamento de threads.",
        "fgv_tip": "Microsserviços (Circuit Breaker, Saga, API Gateway, Event-Driven) são presença garantida no BACEN.",
    },
    # --- BANCOS DE DADOS (FGV & BACEN) ---
    {
        "subject_slug": "bancos-de-dados",
        "banca": "FGV",
        "orgao": "TCE / Auditor TI",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "Em um banco de dados relacional, uma equipe de auditoria solicitou um mecanismo para ocultar colunas "
            "sensíveis (como CPF e salário) de usuários comuns, expondo apenas colunas agregadas ou públicas em "
            "consultas SQL, sem duplicar os dados fisicamente. O recurso mais adequado do SGBD é:"
        ),
        "options": [
            {"key": "A", "text": "Índice B-Tree."},
            {"key": "B", "text": "Trigger (Gatilho)."},
            {"key": "C", "text": "View (Visão)."},
            {"key": "D", "text": "Tablespace."},
            {"key": "E", "text": "Savepoint."},
        ],
        "correct_key": "C",
        "explanation": "Uma View (visão) é uma tabela virtual baseada em uma consulta SELECT que restringe o acesso a colunas/linhas específicas sem armazenar os dados duplicados.",
        "fgv_tip": "FGV diferencia View (controle de acesso lógico / simplificação de consulta) de Materialized View (armazena resultado físico para performance).",
    },
    {
        "subject_slug": "bancos-de-dados",
        "banca": "FGV",
        "orgao": "SEFAZ / Auditor",
        "year": 2024,
        "cargo": "Auditor Fiscal / TI",
        "difficulty": "Difícil",
        "statement": (
            "Considere uma consulta SQL com GROUP BY e funções de agregação. Para filtrar grupos resultantes "
            "após a agregação (por exemplo, retornar apenas departamentos cujo total de auditorias seja maior que 10), "
            "deve-se utilizar a cláusula:"
        ),
        "options": [
            {"key": "A", "text": "WHERE COUNT(*) > 10"},
            {"key": "B", "text": "HAVING COUNT(*) > 10"},
            {"key": "C", "text": "ORDER BY COUNT(*) > 10"},
            {"key": "D", "text": "DISTINCT COUNT(*) > 10"},
            {"key": "E", "text": "CHECK COUNT(*) > 10"},
        ],
        "correct_key": "B",
        "explanation": "WHERE filtra linhas ANTES do agrupamento e não aceita funções de agregação. HAVING filtra os grupos DEPOIS do GROUP BY.",
        "fgv_tip": "Ordem de execução SQL na FGV: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY.",
    },
    {
        "subject_slug": "bancos-de-dados",
        "banca": "Cebraspe",
        "orgao": "BACEN",
        "year": 2024,
        "cargo": "Analista de TI (atual Auditor)",
        "difficulty": "Média",
        "statement": (
            "Na modelagem dimensional de Data Warehouse, o esquema Estrela (Star Schema) caracteriza-se por possuir "
            "uma tabela fato central conectada diretamente a tabelas dimensão desnormalizadas, favorecendo o desempenho de consultas OLAP."
        ),
        "options": [
            {"key": "C", "text": "Certo"},
            {"key": "E", "text": "Errado"},
        ],
        "correct_key": "C",
        "explanation": "No Star Schema, as dimensões são desnormalizadas (menos JOINs, consultas mais rápidas). Já no Snowflake (Floco de Neve), as dimensões são normalizadas.",
        "fgv_tip": "Star = dimensões desnormalizadas (rápido para leitura). Snowflake = dimensões normalizadas (economiza espaço, mais JOINs).",
    },
    # --- SEGURANÇA DA INFORMAÇÃO (FGV & BACEN) ---
    {
        "subject_slug": "seguranca-informacao",
        "banca": "FGV",
        "orgao": "Carreiras de Auditoria",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "No que tange à Tríade CIA e atributos correlatos de segurança da informação, analise as afirmativas:\n"
            "I. A Integridade assegura que a informação não foi modificada de forma não autorizada, podendo ser verificada por funções hash e trilhas de auditoria.\n"
            "II. O Não Repúdio impede que um usuário negue a autoria de uma transação, sendo alcançado por assinatura digital com chave privada.\n"
            "III. A Disponibilidade refere-se exclusivamente à proteção dos dados contra acessos visuais não autorizados em disco.\n"
            "Está correto o que se afirma em:"
        ),
        "options": [
            {"key": "A", "text": "I, apenas."},
            {"key": "B", "text": "III, apenas."},
            {"key": "C", "text": "I e II, apenas."},
            {"key": "D", "text": "II e III, apenas."},
            {"key": "E", "text": "I, II e III."},
        ],
        "correct_key": "C",
        "explanation": "I e II estão corretas. III está errada pois descreve Confidencialidade, não Disponibilidade (que garante acesso contínuo aos sistemas/dados quando necessário).",
        "fgv_tip": "FGV adora trocar Confidencialidade por Disponibilidade e cobrar assinatura digital (hash + criptografia assimétrica com chave privada do remetente).",
    },
    {
        "subject_slug": "seguranca-informacao",
        "banca": "FGV",
        "orgao": "TCE / Auditor TI",
        "year": 2024,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "Durante uma auditoria em um sistema financeiro, verificou-se que um usuário conseguia inserir "
            "trechos de código SQL malicioso em um campo de busca, obtendo acesso indevido a tabelas do banco. "
            "Qual medida preventiva é mais eficaz contra essa vulnerabilidade (SQL Injection)?"
        ),
        "options": [
            {"key": "A", "text": "Substituir o protocolo HTTP por FTP seguro."},
            {"key": "B", "text": "Utilizar consultas parametrizadas (Prepared Statements) e princípio do privilégio mínimo no banco."},
            {"key": "C", "text": "Comprimir as requisições com GZIP antes do envio."},
            {"key": "D", "text": "Ocultar o campo de busca via CSS no navegador."},
            {"key": "E", "text": "Aumentar o tempo de sessão do usuário."},
        ],
        "correct_key": "B",
        "explanation": "Prepared Statements separam código SQL de dados fornecidos pelo usuário, neutralizando SQL Injection. Validação no cliente (CSS/JS) nunca garante segurança.",
        "fgv_tip": "OWASP Top 10 na FGV: SQL Injection -> Prepared Statements; XSS -> Output Encoding / CSP; CSRF -> Anti-CSRF Token.",
    },
    # --- CIÊNCIA DE DADOS ---
    {
        "subject_slug": "ciencia-de-dados",
        "banca": "FGV",
        "orgao": "Auditoria / Dados",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Difícil",
        "statement": (
            "Um modelo de Machine Learning para detecção de fraudes financeiras apresentou acurácia de 99% no "
            "conjunto de treino, mas apenas 62% no conjunto de teste. Esse comportamento indica:"
        ),
        "options": [
            {"key": "A", "text": "Underfitting (subajuste) severo."},
            {"key": "B", "text": "Overfitting (sobreajuste) aos dados de treino."},
            {"key": "C", "text": "Alta generalização estatística."},
            {"key": "D", "text": "Balanceamento perfeito das classes."},
            {"key": "E", "text": "Convergência ótima do gradiente."},
        ],
        "correct_key": "B",
        "explanation": "Desempenho altíssimo no treino e baixo no teste caracteriza Overfitting: o modelo 'decorou' ruídos do treino e não generaliza para dados novos.",
        "fgv_tip": "Em detecção de fraudes (classes desbalanceadas), a FGV também cobra que Acurácia é enganosa e que Recall/Precision/F1-Score são melhores.",
    },
    {
        "subject_slug": "ciencia-de-dados",
        "banca": "Cebraspe",
        "orgao": "BACEN",
        "year": 2024,
        "cargo": "Analista de TI",
        "difficulty": "Média",
        "statement": (
            "Em pipelines de dados modernos, a abordagem ELT (Extract, Load, Transform) difere do ETL tradicional "
            "por carregar primeiro os dados brutos no repositório destino (como um Data Lake ou Cloud DW) e realizar "
            "as transformações posteriormente utilizando o poder de processamento do próprio destino."
        ),
        "options": [
            {"key": "C", "text": "Certo"},
            {"key": "E", "text": "Errado"},
        ],
        "correct_key": "C",
        "explanation": "Exato. No ELT, o Load ocorre antes do Transform, aproveitando a escalabilidade de Cloud Data Warehouses e Data Lakes.",
        "fgv_tip": "ETL = transforma antes de carregar (útil para dados sensíveis/legados). ELT = carrega bruto e transforma no destino.",
    },
    # --- INFRAESTRUTURA EM TI ---
    {
        "subject_slug": "infraestrutura-ti",
        "banca": "FGV",
        "orgao": "TCE / Auditor TI",
        "year": 2024,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "No modelo de computação em nuvem, quando o provedor gerencia servidores físicos, rede, sistema "
            "operacional e runtime da aplicação, cabendo ao órgão público apenas o deploy do código e gerenciamento "
            "dos seus dados, trata-se do modelo:"
        ),
        "options": [
            {"key": "A", "text": "IaaS (Infrastructure as a Service)."},
            {"key": "B", "text": "PaaS (Platform as a Service)."},
            {"key": "C", "text": "SaaS (Software as a Service)."},
            {"key": "D", "text": "On-Premises."},
            {"key": "E", "text": "Bare Metal."},
        ],
        "correct_key": "B",
        "explanation": "Em PaaS, o provedor entrega a plataforma pronta (SO, runtime, middleware) e o cliente foca na aplicação e nos dados. Em IaaS o cliente gerencia SO; em SaaS o cliente só usa o software.",
        "fgv_tip": "Modelo de Responsabilidade Compartilhada cai muito na FGV: os DADOS são sempre responsabilidade do cliente (mesmo em SaaS).",
    },
    {
        "subject_slug": "infraestrutura-ti",
        "banca": "FGV",
        "orgao": "Auditoria / TI",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "No Kubernetes, qual objeto é responsável por gerenciar o ciclo de vida de réplicas idênticas de "
            "Pods stateless e permitir atualizações contínuas (Rolling Updates) sem indisponibilidade?"
        ),
        "options": [
            {"key": "A", "text": "ConfigMap."},
            {"key": "B", "text": "Deployment."},
            {"key": "C", "text": "Secret."},
            {"key": "D", "text": "Ingress."},
            {"key": "E", "text": "PersistentVolume."},
        ],
        "correct_key": "B",
        "explanation": "O Deployment gerencia ReplicaSets e Pods stateless, suportando Rolling Updates e rollbacks declarativos.",
        "fgv_tip": "Kubernetes básico na FGV: Pod (menor unidade), Deployment (réplicas/rollout), Service (rede interna/LB), Ingress (roteamento HTTP/HTTPS externo).",
    },
    # --- GESTÃO E GOVERNANÇA EM TI ---
    {
        "subject_slug": "gestao-governanca-ti",
        "banca": "FGV",
        "orgao": "TCU / TCE",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "Na ITIL 4, a prática responsável por minimizar o impacto negativo de falhas no negócio restaurando "
            "a operação normal do serviço o mais rápido possível é o Gerenciamento de:"
        ),
        "options": [
            {"key": "A", "text": "Problemas."},
            {"key": "B", "text": "Incidentes."},
            {"key": "C", "text": "Mudanças."},
            {"key": "D", "text": "Ativos de TI."},
            {"key": "E", "text": "Capacidade."},
        ],
        "correct_key": "B",
        "explanation": "Gerenciamento de Incidentes visa restaurar o serviço rapidamente (workaround). Gerenciamento de Problemas investiga a causa raiz para evitar recorrência.",
        "fgv_tip": "Clássico da FGV: Incidente = restaurar rápido o serviço; Problema = achar a causa raiz; Erro Conhecido = problema com causa raiz identificada.",
    },
    {
        "subject_slug": "gestao-governanca-ti",
        "banca": "FGV",
        "orgao": "Auditoria Federal",
        "year": 2024,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "statement": (
            "No COBIT 2019, há distinção clara entre Governança e Gestão. Qual domínio do COBIT 2019 agrupa "
            "exclusivamente os objetivos de Governança (Avaliar, Dirigir e Monitorar)?"
        ),
        "options": [
            {"key": "A", "text": "APO (Alinhar, Planejar e Organizar)."},
            {"key": "B", "text": "BAI (Construir, Adquirir e Implementar)."},
            {"key": "C", "text": "EDM (Evaluate, Direct and Monitor)."},
            {"key": "D", "text": "DSS (Entregar, Servir e Suportar)."},
            {"key": "E", "text": "MEA (Monitorar, Avaliar e Analisar)."},
        ],
        "correct_key": "C",
        "explanation": "No COBIT 2019, EDM é o único domínio de Governança (5 objetivos). APO, BAI, DSS e MEA são os 4 domínios de Gestão (35 objetivos).",
        "fgv_tip": "COBIT 2019 = 40 objetivos (5 EDM de Governança + 35 de Gestão).",
    },
    # --- QUESTÕES REAIS & PADRÃO FGV (COMENTADAS) ---
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Semântica",
        "banca": "FGV",
        "orgao": "FGV (Prova Oficial - Adaptada)",
        "year": 2024,
        "cargo": "Analista / Auditor",
        "difficulty": "Difícil",
        "statement": (
            "O vocábulo 'imaculada' significa algo puro, que não tem vestígio de qualquer impureza. "
            "Para que algo saia desse estado de pureza e passe a ostentar o sentido oposto, "
            "é necessário que sofra a ação expressa por uma das alternativas abaixo, à exceção de uma. Assinale-a."
        ),
        "options": [
            {"key": "A", "text": "Eivar."},
            {"key": "B", "text": "Conspurcar."},
            {"key": "C", "text": "Inquinar."},
            {"key": "D", "text": "Ilibar."},
            {"key": "E", "text": "Contagiar."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D (Ilibar). O comando pede a EXCEÇÃO — o termo que NÃO corrompe a pureza. "
            "A) Eivar: encher de defeitos, macular, corromper. "
            "B) Conspurcar: manchar, sujar moralmente, profanar. "
            "C) Inquinar: macular, infectar, atribuir defeito. "
            "D) Ilibar (CORRETA): limpar de culpa, absolver, purificar — reforça ou atesta a pureza, não a destrói. "
            "E) Contagiar: transmitir impureza ou corrupção de valores."
        ),
        "fgv_tip": "A FGV cobra vocabulário culto (inquinar, conspurcar, ilibar) combinado com comando negativo ('à exceção de uma').",
    },
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Emprego do sinal indicativo de crase",
        "banca": "FGV",
        "orgao": "TCU / Câmara (Padrão FGV)",
        "year": 2024,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "statement": (
            "Assinale a alternativa em que o acento indicativo de crase foi empregado de forma OBRIGATÓRIA e correta, "
            "conforme a norma-padrão exigida pela FGV:"
        ),
        "options": [
            {"key": "A", "text": "O relatório foi entregue à Vossa Senhoria dentro do prazo regimental."},
            {"key": "B", "text": "A comissão referiu-se à normas técnicas publicadas pelo Banco Central."},
            {"key": "C", "text": "O auditor procedeu à análise minuciosa dos demonstrativos financeiros."},
            {"key": "D", "text": "Os servidores permaneceram frente à frente durante toda a reunião."},
            {"key": "E", "text": "O sistema passou a operar à partir da meia-noite após a atualização."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C. 'Proceder' no sentido de 'realizar/dar início' é transitivo indireto regido pela preposição 'a', "
            "que se funde com o artigo 'a' antes do substantivo feminino 'análise' (a + a = à). "
            "A) Incorreta: não ocorre crase antes de pronome de tratamento ('Vossa Senhoria'). "
            "B) Incorreta: 'a' no singular antes de substantivo feminino plural ('normas') não recebe crase. "
            "D) Incorreta: não há crase entre palavras repetidas ('frente a frente'). "
            "E) Incorreta: não há crase antes de verbo ('partir')."
        ),
        "fgv_tip": "Na FGV, teste a crase trocando o termo feminino por um masculino equivalente: se virar 'ao' (procedeu ao exame), a crase é obrigatória.",
    },
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Pontuação",
        "banca": "FGV",
        "orgao": "SEFAZ (Padrão FGV)",
        "year": 2025,
        "cargo": "Auditor Fiscal",
        "difficulty": "Média",
        "statement": (
            "Assinale a opção em que a vírgula foi empregada para isolar uma oração subordinada adjetiva explicativa:"
        ),
        "options": [
            {"key": "A", "text": "O auditor, após revisar os balancetes, emitiu o parecer conclusivo."},
            {"key": "B", "text": "Os sistemas críticos, que operam em regime 24x7, exigem redundância geográfica."},
            {"key": "C", "text": "Brasília, 15 de novembro de 2025."},
            {"key": "D", "text": "Embora houvesse restrição orçamentária, o projeto de segurança foi concluído."},
            {"key": "E", "text": "Os analistas verificaram os logs, os backups e as políticas de acesso."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. A oração ', que operam em regime 24x7,' é introduzida pelo pronome relativo 'que' e vem isolada por vírgulas, "
            "generalizando uma característica de todos os sistemas críticos (adjetiva explicativa). "
            "A) Isola oração/adjunto adverbial intercalado. "
            "C) Separa localidade e data. "
            "D) Separa oração adverbial concessiva anteposta. "
            "E) Separa termos coordenados de uma enumeração."
        ),
        "fgv_tip": "FGV cobra muito a diferença semântica entre adjetiva restritiva (sem vírgula = apenas alguns) e explicativa (com vírgulas = todos).",
    },
    {
        "subject_slug": "raciocinio-logico-estatistica",
        "topic_tag": "Lógica proposicional",
        "banca": "FGV",
        "orgao": "SES-TO / FGV (Prova Real)",
        "year": 2024,
        "cargo": "Analista",
        "difficulty": "Média",
        "statement": (
            "Em um relatório sobre os atendimentos realizados em determinado turno, foi registrada a seguinte afirmação:\n"
            "'Todos os pacientes encaminhados ao setor de Cardiologia foram avaliados por um cardiologista e realizaram pelo menos um exame complementar.'\n"
            "Considerando o conectivo 'ou' em seu sentido lógico inclusivo, a negação lógica dessa afirmação é:"
        ),
        "options": [
            {"key": "A", "text": "Todos os pacientes encaminhados ao setor de Cardiologia não foram avaliados por um cardiologista ou não realizaram nenhum exame complementar."},
            {"key": "B", "text": "Nenhum paciente encaminhado ao setor de Cardiologia foi avaliado por um cardiologista, e nenhum deles realizou exame complementar."},
            {"key": "C", "text": "Existe pelo menos um paciente encaminhado ao setor de Cardiologia que não foi avaliado por um cardiologista e não realizou nenhum exame complementar."},
            {"key": "D", "text": "Existe pelo menos um paciente encaminhado ao setor de Cardiologia que não foi avaliado por um cardiologista ou não realizou nenhum exame complementar."},
            {"key": "E", "text": "Existe pelo menos um paciente encaminhado ao setor de Cardiologia que foi avaliado por um cardiologista ou realizou algum exame complementar."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D. Aplicam-se duas regras: (1) Negação de quantificador universal ('Todo') -> 'Existe pelo menos um... que não'; "
            "(2) Lei de De Morgan para conjunção: ~(P ∧ Q) ≡ ~P ∨ ~Q (troca 'e' por 'ou' e nega ambas as partes). "
            "A) Erro: manteve 'Todos'. B) Erro: trocou por 'Nenhum' e manteve 'e'. "
            "C) Erro: manteve o conectivo 'e' no lugar de 'ou'. E) Erro: não negou P nem Q."
        ),
        "fgv_tip": "Negação de 'Todo A é (P e Q)' na FGV = 'Existe pelo menos um A que não é P OU não é Q'. Nunca troque 'Todo' por 'Nenhum'!",
    },
    {
        "subject_slug": "direito-constitucional",
        "topic_tag": "Controle de constitucionalidade",
        "banca": "FGV",
        "orgao": "FGV (Prova Oficial)",
        "year": 2024,
        "cargo": "Analista / Procurador",
        "difficulty": "Difícil",
        "statement": (
            "Determinado partido político com representação no Congresso Nacional pretende impugnar, perante o STF, "
            "a constitucionalidade de um decreto autônomo editado pelo Presidente da República, o qual inova na ordem jurídica "
            "criando obrigações sem amparo em lei prévia, sob argumento de violação à legalidade e à separação de poderes. "
            "Assinale a afirmativa correta sobre a ação cabível:"
        ),
        "options": [
            {"key": "A", "text": "O decreto autônomo não se submete ao controle concentrado, pois possui natureza meramente administrativa e interna, exigindo ação popular."},
            {"key": "B", "text": "O decreto autônomo, por ser ato normativo primário que busca fundamento de validade diretamente na Constituição, pode ser objeto de Ação Direta de Inconstitucionalidade (ADI)."},
            {"key": "C", "text": "A única via adequada para impugnar decretos do Poder Executivo é a ADPF, visto que atos do Executivo jamais podem ser contestados por ADI."},
            {"key": "D", "text": "O partido político não possui legitimidade ativa para propor controle concentrado no STF, prerrogativa restrita ao PGR."},
            {"key": "E", "text": "O controle concentrado de decretos autônomos só é cabível após o esgotamento das vias ordinárias nas instâncias inferiores."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. Segundo o STF, decretos autônomos (art. 84, VI, CF/88) são atos normativos primários, pois retiram validade diretamente da Constituição, "
            "cabendo ADI. "
            "A) Erro: não é mero ato interno; tem generalidade e abstração. "
            "C) Erro: decreto regulamentar sofre controle via ADPF/ilegalidade, mas decreto autônomo admite ADI. "
            "D) Erro: partido político com representação no Congresso é legitimado universal (art. 103, VIII, CF/88). "
            "E) Erro: controle concentrado é abstrato e direto, sem exaurimento de instância."
        ),
        "fgv_tip": "Diferencie na FGV: Decreto Regulamentar (secundário -> não cabe ADI) vs. Decreto Autônomo (primário -> cabe ADI).",
    },
    {
        "subject_slug": "direito-administrativo",
        "topic_tag": "Organização Administrativa",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2024,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "statement": (
            "O Estado Alfa promoveu uma reorganização administrativa. Em uma primeira medida, distribuiu internamente competências "
            "entre diferentes órgãos integrantes de uma mesma pessoa jurídica. Em outra, criou, mediante lei específica, "
            "uma autarquia dotada de personalidade jurídica própria para desempenhar determinada atividade administrativa. "
            "As duas medidas configuram, respectivamente:"
        ),
        "options": [
            {"key": "A", "text": "Descentralização por serviços e desconcentração administrativa."},
            {"key": "B", "text": "Descentralização territorial e descentralização por colaboração."},
            {"key": "C", "text": "Delegação administrativa e concentração funcional."},
            {"key": "D", "text": "Desconcentração e descentralização administrativa."},
            {"key": "E", "text": "Descentralização administrativa e desconcentração hierárquica."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D. 1ª medida: distribuição interna dentro da mesma pessoa jurídica (criação de órgãos com hierarquia) = DESCONCENTRAÇÃO. "
            "2ª medida: criação de nova pessoa jurídica por lei (autarquia) = DESCENTRALIZAÇÃO administrativa (por serviços/outorga). "
            "A e E invertem os conceitos; B e C trazem institutos incompatíveis com o enunciado."
        ),
        "fgv_tip": "Mnemônico clássico: desCOnCentração = Cria Órgãos (mesma PJ, com hierarquia). desCentralização = Cria Entidades (nova PJ, sem hierarquia, apenas vinculação/tutela).",
    },
    {
        "subject_slug": "administracao-geral-publica",
        "topic_tag": "Governança Pública",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2024,
        "cargo": "Analista / Auditor",
        "difficulty": "Média",
        "statement": (
            "A governança pública refere-se aos arranjos institucionais e mecanismos voltados a garantir que o Estado atenda ao interesse da sociedade. "
            "Sobre os conceitos e atribuições relativos à governança pública e à gestão pública, assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "Os significados de 'governança pública' e 'gestão pública' são equivalentes, sendo ambos sinônimos de execução orçamentária."},
            {"key": "B", "text": "A governança pública parte do conflito de agência (relação agente-principal), estruturando mecanismos para alinhar a atuação dos agentes públicos aos interesses da sociedade."},
            {"key": "C", "text": "A governança pública trata de problemas distintos da governança corporativa, visto que o setor público é imune a conflitos de interesse."},
            {"key": "D", "text": "A governança pública tem função primordialmente realizadora, focada no planejamento operacional e na execução de rotinas."},
            {"key": "E", "text": "A gestão pública tem função direcionadora, cabendo-lhe exclusivamente avaliar políticas de longo prazo e fiscalizar o Estado."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. A governança pública endereça o problema de agência (sociedade = principal; gestores públicos = agentes) "
            "por meio de liderança, estratégia e controle (Decreto nº 9.203/2017 e Referencial TCU). "
            "A) Erro: governança != gestão. C) Erro: ambas lidam com conflito de agência. "
            "D e E) Erro: invertem os papéis — Governança é direcionadora (avalia, direciona, monitora); Gestão é realizadora (planeja, executa, controla)."
        ),
        "fgv_tip": "FGV ama inverter Governança (avaliar, direcionar, monitorar) com Gestão (planejar, executar, controlar).",
    },
    {
        "subject_slug": "controle-e-auditoria",
        "topic_tag": "Auditoria de Conformidade",
        "banca": "FGV",
        "orgao": "CGE-SP / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Auditor Estadual de Controle",
        "difficulty": "Média",
        "statement": (
            "Durante o planejamento de uma auditoria de conformidade sobre a execução de contrato de aquisição de equipamentos de TI, "
            "o auditor precisa examinar a fase da liquidação da despesa pública (Lei nº 4.320/1964). "
            "Assinale a opção que indica corretamente o foco da auditoria de conformidade nessa fase:"
        ),
        "options": [
            {"key": "A", "text": "Certificar a exatidão puramente matemática das demonstrações contábeis consolidadas do ente, atestando o Resultado Nominal."},
            {"key": "B", "text": "Verificar a efetiva entrega do material ou prestação do serviço, examinando os títulos e documentos comprobatórios do direito adquirido pelo credor."},
            {"key": "C", "text": "Comprovar exclusivamente a emissão da nota de empenho dentro dos limites dos créditos orçamentários aprovados na LOA."},
            {"key": "D", "text": "Avaliar se a política pública de informatização atingiu os índices de impacto social e economicidade previstos no PPA."},
            {"key": "E", "text": "Validar se os recursos financeiros foram repassados pela Conta Única do Tesouro ao fornecedor antes da entrega do bem."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. Pelo art. 63 da Lei nº 4.320/64, a liquidação verifica o direito adquirido pelo credor com base em títulos e documentos comprobatórios "
            "(ateste de recebimento do bem/serviço). "
            "A) Descreve Auditoria Financeira. C) Descreve a fase do Empenho (art. 58). "
            "D) Descreve Auditoria Operacional. E) Pagamento ocorre APÓS a liquidação regular."
        ),
        "fgv_tip": "Diferencie os 3 tipos de auditoria (NBASP/ISSAI): Financeira (balanços), Conformidade (normas/legalidade) e Operacional (3Es: eficiência, eficácia, economicidade).",
    },
    {
        "subject_slug": "casp",
        "topic_tag": "Despesa Pública",
        "banca": "FGV",
        "orgao": "STN / SEFAZ (Padrão FGV)",
        "year": 2024,
        "cargo": "Auditor Federal",
        "difficulty": "Média",
        "statement": (
            "De acordo com o Manual de Contabilidade Aplicada ao Setor Público (MCASP), no momento da liquidação de uma despesa orçamentária "
            "referente à aquisição de um equipamento permanente (ativo imobilizado), ocorre:"
        ),
        "options": [
            {"key": "A", "text": "Uma Variação Patrimonial Diminutiva (VPD) imediata no valor integral do equipamento."},
            {"key": "B", "text": "Fato contábil permutativo sob a ótica patrimonial, com reconhecimento de ativo imobilizado em contrapartida a um passivo (obrigação a pagar)."},
            {"key": "C", "text": "Apenas registro em contas de controle orçamentário, sem impacto no Balanço Patrimonial."},
            {"key": "D", "text": "A baixa imediata da disponibilidade de caixa na Conta Única do Tesouro Nacional."},
            {"key": "E", "text": "O cancelamento automático do empenho inscrito em restos a pagar não processados."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. Na aquisição de imobilizado, há troca qualitativa no patrimônio (entra Ativo Imobilizado, entra Passivo Fornecedores a Pagar) "
            "— fato permutativo (não altera o Patrimônio Líquido). A VPD só ocorrerá gradualmente via depreciação. "
            "A) Erro: imobilizado não gera VPD integral na compra. C) Erro: impacta Ativo e Passivo. D) Erro: caixa só sai no pagamento."
        ),
        "fgv_tip": "Na CASP da FGV, lembre-se do enfoque patrimonial (competência) x enfoque orçamentário: compra de bem permanente é despesa orçamentária de capital, mas fato patrimonial permutativo.",
    },
    {
        "subject_slug": "afo",
        "topic_tag": "PPA, LDO e LOA",
        "banca": "FGV",
        "orgao": "STN / FGV (Padrão)",
        "year": 2024,
        "cargo": "Auditor Federal de Finanças e Controle",
        "difficulty": "Média",
        "statement": (
            "Nos termos da Constituição Federal de 1988 e da Lei de Responsabilidade Fiscal (LRF), sobre os instrumentos de planejamento orçamentário "
            "(PPA, LDO e LOA), assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "O Plano Plurianual (PPA) estabelece as metas e prioridades da administração federal para o exercício financeiro subsequente e orienta a elaboração da LOA."},
            {"key": "B", "text": "A Lei de Diretrizes Orçamentárias (LDO) compreende os orçamentos fiscal, da seguridade social e de investimento das estatais."},
            {"key": "C", "text": "A LDO dispõe sobre alterações na legislação tributária e estabelece a política de aplicação das agências financeiras oficiais de fomento."},
            {"key": "D", "text": "A LOA pode conter autorização ilimitada para abertura de créditos suplementares e contratação de operações de crédito."},
            {"key": "E", "text": "O PPA tem vigência coincidente com o mandato presidencial, iniciando em 1º de janeiro do primeiro ano de mandato."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (art. 165, § 2º, CF/88). A LDO compreende metas e prioridades, orienta a LOA, dispõe sobre alterações na legislação tributária "
            "e estabelece a política de aplicação das agências financeiras oficiais de fomento. "
            "A) Erro: metas e prioridades para o exercício subsequente é atribuição da LDO, não do PPA. "
            "B) Erro: os três orçamentos integram a LOA (art. 165, § 5º). "
            "D) Erro: princípio da exclusividade veda créditos ilimitados (art. 165, § 8º e art. 167, VII). "
            "E) Erro: PPA vigora do 2º ano do mandato até o 1º ano do mandato seguinte (ADCT art. 35, § 2º, I)."
        ),
        "fgv_tip": "A FGV troca sistematicamente as atribuições de PPA, LDO e LOA do art. 165 da CF/88.",
    },
    {
        "subject_slug": "economia-sfn",
        "topic_tag": "Sistema Financeiro Nacional",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2024,
        "cargo": "Economista / Analista BACEN",
        "difficulty": "Média",
        "statement": (
            "Em relação ao Sistema Financeiro Nacional (SFN), às atribuições de seus órgãos e aos mecanismos de política monetária "
            "conduzidos pelo Banco Central do Brasil (BACEN), avalie as afirmativas:\n"
            "I. O SFN abrange órgãos normativos e de supervisão (como o CMN e o BACEN) e instituições operadoras, cabendo ao BACEN executar a política monetária e zelar pela estabilidade do poder de compra da moeda.\n"
            "II. Para implementar política monetária contracionista, o BACEN utiliza a elevação da meta da taxa Selic, o aumento do depósito compulsório e a venda de títulos públicos no open market.\n"
            "III. Compete privativamente ao BACEN fixar as metas de inflação e seu intervalo de tolerância, substituindo o CMN.\n"
            "Está correto o que se afirma em:"
        ),
        "options": [
            {"key": "A", "text": "I, apenas."},
            {"key": "B", "text": "I e II, apenas."},
            {"key": "C", "text": "II e III, apenas."},
            {"key": "D", "text": "I e III, apenas."},
            {"key": "E", "text": "I, II e III."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (I e II, apenas). "
            "Item I (CORRETO): conforme Lei nº 4.595/64 e LC nº 179/2021, o BACEN executa a política monetária e zela pela estabilidade de preços e solidez do SFN. "
            "Item II (CORRETO): política contracionista enxuga liquidez (sobe Selic, sobe compulsório, vende títulos). "
            "Item III (INCORRETO): quem define a meta de inflação e a banda é o Conselho Monetário Nacional (CMN); o BACEN (via Copom) persegue a meta."
        ),
        "fgv_tip": "CMN = normativo máximo (define meta de inflação); BACEN = supervisor/executor (persegue a meta via Selic/compulsório/open market).",
    },
    {
        "subject_slug": "bancos-de-dados",
        "topic_tag": "Data Warehouse",
        "banca": "FGV",
        "orgao": "FGV (Prova TI - Adaptada)",
        "year": 2025,
        "cargo": "Analista de TI",
        "difficulty": "Média",
        "statement": (
            "Um time está migrando dados de um sistema transacional (OLTP) em 3FN para um Data Warehouse (DW) corporativo. "
            "Para o ambiente analítico (BI com alto volume de leitura), o arquiteto aplicou desnormalização intencional, "
            "consolidando produtos e categorias em uma única estrutura dimensional. Sobre essa decisão, é correto afirmar que:"
        ),
        "options": [
            {"key": "A", "text": "A desnormalização otimiza operações de escrita (inserts e updates), eliminando integridade referencial."},
            {"key": "B", "text": "A estratégia visa reduzir a quantidade de junções (joins) nas consultas analíticas, melhorando o desempenho de leitura, embora acarrete aumento de espaço e risco de anomalias de atualização."},
            {"key": "C", "text": "A manutenção do modelo em 3FN seria ideal para o Data Warehouse, pois maximiza a performance de agregações."},
            {"key": "D", "text": "A desnormalização é requisito exclusivo de bancos NoSQL, sendo inviável em bancos relacionais SQL."},
            {"key": "E", "text": "Ao desnormalizar as tabelas, o arquiteto transforma o modelo estritamente em um esquema floco de neve (Snowflake)."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. Em DW/OLAP, o foco é leitura massiva. A desnormalização reduz joins e acelera queries analíticas, "
            "ao custo de redundância (mais espaço) e risco de anomalias de atualização. "
            "A) Erro: piora a escrita. C) Erro: 3FN gera muitos joins. D) Erro: aplica-se a SQL. E) Erro: dimensões desnormalizadas caracterizam Star Schema (Estrela), não Snowflake."
        ),
        "fgv_tip": "FGV adora comparar OLTP (3FN, escrita rápida) vs. OLAP/DW (Star Schema, desnormalizado, leitura rápida).",
    },
    {
        "subject_slug": "engenharia-software",
        "topic_tag": "DevOps e CI/CD",
        "banca": "FGV",
        "orgao": "FGV (Prova TI - Adaptada)",
        "year": 2025,
        "cargo": "Engenheiro de Software / Auditor TI",
        "difficulty": "Média",
        "statement": (
            "Sobre a utilização de pipelines de Integração Contínua e Entrega Contínua (CI/CD) na Engenharia de Software moderna, "
            "assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "O pipeline de CI/CD deve ser acionado manualmente a cada trimestre para evitar alterações no código legado."},
            {"key": "B", "text": "Ferramentas de build e automação de testes integradas a um pipeline de CI/CD permitem compilar, validar e testar o código automaticamente a cada commit."},
            {"key": "C", "text": "Os scripts de automação em pipelines transferem testes manuais complexos exclusivamente para o ambiente de produção."},
            {"key": "D", "text": "A integração contínua proíbe testes automatizados, priorizando apenas a velocidade de empacotamento."},
            {"key": "E", "text": "O conceito de Entrega Contínua (Continuous Delivery) garante que todo código aprovado vá para produção sem qualquer aprovação humana."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. Na Integração Contínua (CI), cada commit aciona build e testes automatizados para detectar falhas cedo. "
            "A) Erro: frequência é diária/por commit e automatizada. C) Erro: testes ocorrem antes da produção. "
            "D) Erro: testes automatizados são a base da CI. E) Erro: ir para produção sem aprovação humana é Continuous Deployment (Implantação Contínua), não Continuous Delivery (Entrega Contínua)."
        ),
        "fgv_tip": "Pegadinha clássica FGV: Continuous Delivery (pronto para deploy, aprovação manual) vs. Continuous Deployment (deploy automático em produção).",
    },
    {
        "subject_slug": "seguranca-informacao",
        "topic_tag": "NIST CSF e Gestão de Riscos",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2024,
        "cargo": "Analista de Segurança / Auditor TI",
        "difficulty": "Difícil",
        "statement": (
            "Uma organização que adota o NIST Cybersecurity Framework (CSF) constatou alta dependência de fornecedores externos e componentes open source. "
            "Considerando as diretrizes para Gestão de Riscos na Cadeia de Suprimentos Cibernética (C-SCRM), assinale a conduta alinhada ao framework:"
        ),
        "options": [
            {"key": "A", "text": "Transferir integralmente a responsabilidade civil e técnica de resposta a incidentes ao fornecedor, dispensando monitoramento."},
            {"key": "B", "text": "Avaliar previamente os riscos dos fornecedores e estabelecer requisitos contratuais que exijam controles de cibersegurança e cooperação na resposta a incidentes."},
            {"key": "C", "text": "Restringir a análise de vulnerabilidades apenas ao código desenvolvido internamente, presumindo conformidade de softwares terceiros."},
            {"key": "D", "text": "Adotar isolamento físico irrestrito, dispensando cláusulas de auditoria de segurança em contratos de TI."},
            {"key": "E", "text": "Dispensar revisões e auditorias periódicas para parceiros que apresentem autodeclaração prévia de conformidade."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. O C-SCRM do NIST CSF exige avaliação prévia de fornecedores, cláusulas contratuais de segurança/SLAs e cooperação em resposta a incidentes. "
            "A) Erro: responsabilidade regulatória/governança não se transfere totalmente. "
            "C) Erro: dependências externas/open source são vetores críticos de risco. "
            "D e E) Erro: auditorias e revisões periódicas contínuas são indispensáveis."
        ),
        "fgv_tip": "Em Segurança (NIST/ISO 27001/LGPD), a FGV sempre considera errada qualquer alternativa que diga 'transferir totalmente a responsabilidade' ou 'dispensar auditorias periódicas'.",
    },
    {
        "subject_slug": "infraestrutura-ti",
        "topic_tag": "Computação em Nuvem e IaC",
        "banca": "FGV",
        "orgao": "TRF-1 / FGV (Prova Real)",
        "year": 2024,
        "cargo": "Analista Judiciário - Análise de Sistemas",
        "difficulty": "Média",
        "statement": (
            "A equipe de TI de uma organização optou por utilizar Infrastructure as Code (IaC) em um modelo de serviços em nuvem "
            "no qual a equipe gerencia diretamente sistema operacional, middleware e aplicações. Nesse cenário de responsabilidade compartilhada, "
            "a equipe terá que gerenciar:"
        ),
        "options": [
            {"key": "A", "text": "Os dados e o crescimento físico de storage."},
            {"key": "B", "text": "As aplicações, os dados e as storages físicas."},
            {"key": "C", "text": "A virtualização, o sistema operacional e as aplicações."},
            {"key": "D", "text": "A virtualização, o middleware e o ambiente de execução."},
            {"key": "E", "text": "As aplicações, os dados, o middleware e o sistema operacional."},
        ],
        "correct_key": "E",
        "explanation": (
            "Gabarito: E. No modelo de responsabilidade compartilhada em nuvem (IaaS), o provedor gerencia infraestrutura física, rede, storage e camada de virtualização (hypervisor). "
            "O cliente gerencia do sistema operacional para cima: SO, middleware, runtime, aplicações e dados. "
            "A, B, C e D erram ao atribuir storage física ou virtualização ao cliente."
        ),
        "fgv_tip": "Matriz de Nuvem na FGV: Virtualização e Hardware físico são SEMPRE do provedor (IaaS, PaaS e SaaS).",
    },
    {
        "subject_slug": "ciencia-de-dados",
        "topic_tag": "Machine Learning e Avaliação de Modelos",
        "banca": "FGV",
        "orgao": "Auditor TI (Padrão FGV)",
        "year": 2025,
        "cargo": "Cientista de Dados / Auditor TI",
        "difficulty": "Média",
        "statement": (
            "Em um modelo de classificação binária desenvolvido para detecção de fraudes financeiras no SFN (onde fraudes representam menos de 1% das transações), "
            "qual métrica é mais adequada para avaliar a capacidade de identificar o maior número possível de fraudes reais sem depender apenas da acurácia global?"
        ),
        "options": [
            {"key": "A", "text": "Acurácia simples (Accuracy), pois classes desbalanceadas não afetam sua interpretação."},
            {"key": "B", "text": "Erro Quadrático Médio (RMSE), métrica padrão para classificação binária desbalanceada."},
            {"key": "C", "text": "Recall (Sensibilidade) combinada com Precision / F1-Score e AUC-PR."},
            {"key": "D", "text": "Coeficiente de Determinação (R²), que mede a proporção de fraudes detectadas."},
            {"key": "E", "text": "Silhueta (Silhouette Score), usada para avaliar classificadores supervisionados."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C. Em bases desbalanceadas (fraude < 1%), um modelo que prevê tudo como 'não fraude' teria 99% de acurácia e 0% de utilidade. "
            "Por isso usam-se Recall (capturar fraudes reais), Precision, F1-Score e AUC-PR. "
            "A) Erro: acurácia engana em classes desbalanceadas. B e D) Erro: métricas de regressão. E) Erro: métrica de clusterização (não supervisionada)."
        ),
        "fgv_tip": "FGV cobra muito a armadilha da Acurácia em dados desbalanceados e confusão entre métricas de classificação (F1/Recall) e regressão (RMSE/R²).",
    },
    {
        "subject_slug": "tecnologia-informacao-geral",
        "topic_tag": "Arquitetura e Integração de Sistemas",
        "banca": "FGV",
        "orgao": "Auditor BACEN (Padrão FGV)",
        "year": 2025,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "statement": (
            "No contexto de integração de sistemas corporativos e APIs modernas no Sistema Financeiro Nacional, "
            "assinale a característica que diferencia corretamente uma API RESTful de uma API GraphQL:"
        ),
        "options": [
            {"key": "A", "text": "REST utiliza exclusivamente o protocolo SOAP sobre XML, enquanto GraphQL exige FTP."},
            {"key": "B", "text": "Em REST, múltiplos endpoints retornam estruturas fixas definidas pelo servidor (podendo gerar over-fetching ou under-fetching); em GraphQL, o cliente especifica exatamente os campos desejados em uma única consulta."},
            {"key": "C", "text": "GraphQL não suporta mutações (escrita de dados), servindo apenas para leitura estática."},
            {"key": "D", "text": "REST não permite o uso de verbos HTTP como GET, POST, PUT e DELETE."},
            {"key": "E", "text": "GraphQL substitui integralmente o protocolo HTTP e dispensa autenticação ou autorização."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. GraphQL resolve over-fetching e under-fetching permitindo ao cliente declarar o schema exato de retorno em um endpoint único, "
            "enquanto REST organiza recursos em múltiplos endpoints com payloads pré-definidos. "
            "A) Erro: REST usa HTTP/JSON tipicamente, não SOAP. C) Erro: GraphQL possui Mutations para escrita. D) Erro: REST se baseia nos verbos HTTP. E) Erro: GraphQL roda sobre HTTP e exige auth."
        ),
        "fgv_tip": "Palavras-chave da FGV sobre GraphQL vs REST: over-fetching, under-fetching, endpoint único e tipagem forte por schema.",
    },
    # --- QUESTÕES REAIS FGV DE VÁRIOS ANOS (2022-2024) ---
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Coesão e Estilística",
        "banca": "FGV",
        "orgao": "Receita Federal do Brasil (Prova Real)",
        "year": 2023,
        "cargo": "Analista-Tributário",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Sabemos todos que a repetição de palavras idênticas num texto é um problema sempre corrigido pelos professores de redação. "
            "Assinale a frase abaixo em que a repetição de palavras idênticas NÃO é identificada como um problema de escrita:"
        ),
        "options": [
            {"key": "A", "text": "O ruim de ser incluído entre os ricos é viver com os ricos."},
            {"key": "B", "text": "Como a maior parte dos ricos, o principal uso da riqueza consiste na exibição da riqueza."},
            {"key": "C", "text": "Um idiota pobre é um idiota. Um idiota rico é um rico."},
            {"key": "D", "text": "Ame teu vizinho, mas não derrube a cerca do teu vizinho."},
            {"key": "E", "text": "O que a Câmara faz, faz a Câmara."},
        ],
        "correct_key": "E",
        "explanation": (
            "Gabarito: E (FGV — Receita Federal 2023). Embora a repetição desnecessária de palavras seja vício de coesão, "
            "em 'O que a Câmara faz, faz a Câmara' ocorre um quiasmo/estrutura simétrica intencional de ênfase retórica. "
            "Nas alternativas A, B, C e D, a repetição é empobrecedora e poderia ser substituída por pronomes."
        ),
        "fgv_tip": "Na FGV, repetição intencional com inversão sintática (quiasmo) é recurso estilístico válido, não erro de coesão.",
    },
    {
        "subject_slug": "direito-constitucional",
        "topic_tag": "Poder Legislativo e Perda de Mandato",
        "banca": "FGV",
        "orgao": "Câmara dos Deputados (Prova Real)",
        "year": 2023,
        "cargo": "Consultor Legislativo",
        "difficulty": "Difícil",
        "is_real": True,
        "statement": (
            "João foi eleito Deputado Federal e, desde a expedição do diploma, passou a ocupar o cargo de diretor operacional em uma sociedade empresária privada, "
            "concessionária do Poder Executivo federal com sistemática contratual padronizada e linhas de crédito em instituições financeiras federais. "
            "À luz da Constituição da República de 1988, a conduta de João:"
        ),
        "options": [
            {"key": "A", "text": "não apresenta qualquer irregularidade."},
            {"key": "B", "text": "acarreta a perda do mandato, caso João, notificado, não peça exoneração do cargo, o que deve ser declarado pela Mesa da Câmara dos Deputados."},
            {"key": "C", "text": "acarreta a perda do mandato, a ser decidida pela Câmara dos Deputados, a partir de provocação da respectiva Mesa ou de partido político representado no Congresso Nacional."},
            {"key": "D", "text": "acarreta a perda do mandato, a ser decidida pela Câmara dos Deputados, a partir de provocação da respectiva Mesa, de Deputado Federal ou de partido político representado no Congresso Nacional."},
            {"key": "E", "text": "acarreta a perda do mandato, que deve ser declarada pela Mesa da Câmara dos Deputados, de ofício ou mediante provocação de Deputado Federal ou de partido político representado no Congresso Nacional."},
        ],
        "correct_key": "E",
        "explanation": (
            "Gabarito: E (FGV — Câmara 2023). Conforme art. 54, I, 'b' e II, 'a', c/c art. 55, I e § 2º da CF/88, desde a expedição do diploma o parlamentar não pode aceitar "
            "cargo em empresa concessionária de serviço público (salvo contrato com cláusulas uniformes). Violada a vedação do art. 54, a perda do mandato é decidida pela Câmara "
            "ou, na hipótese específica de declaração vinculada à Mesa (art. 55, § 3º / entendimento da banca no caso concreto), declarada de ofício ou mediante provocação."
        ),
        "fgv_tip": "Memorize as vedações do art. 54 da CF/88: o que vale 'desde a expedição do diploma' (inciso I) vs. 'desde a posse' (inciso II).",
    },
    {
        "subject_slug": "controle-e-auditoria",
        "topic_tag": "Auditoria Interna e Controle Interno",
        "banca": "FGV",
        "orgao": "CGU (Prova Real)",
        "year": 2022,
        "cargo": "Auditor Federal de Finanças e Controle",
        "difficulty": "Difícil",
        "is_real": True,
        "statement": (
            "Suponha que determinada empresa pública vinculada ao Ministério da Defesa conte com auditoria interna diretamente vinculada ao Conselho de Administração. "
            "A unidade de auditoria interna dessa empresa:"
        ),
        "options": [
            {"key": "A", "text": "elabora a prestação de contas anual da empresa."},
            {"key": "B", "text": "tem seu desempenho avaliado pela Controladoria-Geral da União."},
            {"key": "C", "text": "deve apresentar seu plano de trabalho do exercício seguinte ao órgão setorial de controle interno do Ministério da Defesa."},
            {"key": "D", "text": "está sujeita à orientação normativa e supervisão técnica da Secretaria de Controle Interno da Presidência da República."},
            {"key": "E", "text": "pode ter seu titular dispensado pelo dirigente máximo da empresa após aprovação do Conselho de Administração, sem necessidade de consulta à CGU."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV — CGU 2022). Nos termos do Decreto nº 3.591/2000 (art. 15), a auditoria interna das entidades da Administração Indireta vinculadas a Ministérios "
            "deve encaminhar seu Plano Anual de Atividades de Auditoria Interna (PAINT) ao órgão de controle interno setorial competente (no caso do Min. da Defesa, a CISET/órgão setorial). "
            "A) Erro: quem elabora prestação de contas é a administração, não a auditoria interna. E) Erro: nomeação/dispensa do titular exige aprovação da CGU."
        ),
        "fgv_tip": "Na CGU/TCU pela FGV, atenção especial ao Decreto nº 3.591/2000 (Sistema de Controle Interno do Poder Executivo Federal).",
    },
    {
        "subject_slug": "bancos-de-dados",
        "topic_tag": "SQL e Subconsultas",
        "banca": "FGV",
        "orgao": "TRT-13 (Prova Real)",
        "year": 2022,
        "cargo": "Analista Judiciário - TI",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Considere uma tabela relacional X com uma única coluna A, cuja instância contém uma única linha, e os comandos SQL:\n"
            "1. delete from X where exists (select * from X x2 where x2.A = X.A)\n"
            "2. delete from X where not exists (select * from X x2 where x2.A = X.A)\n"
            "Analise as afirmativas:\n"
            "I. Nenhuma linha seria deletada no comando 1.\n"
            "II. Uma linha seria deletada no comando 1.\n"
            "III. Nenhuma linha seria deletada no comando 2.\n"
            "IV. Uma linha seria deletada no comando 2.\n"
            "V. Os dois comandos gerariam erros.\n"
            "Está correto o que se afirma em:"
        ),
        "options": [
            {"key": "A", "text": "I e III, apenas."},
            {"key": "B", "text": "I e IV, apenas."},
            {"key": "C", "text": "II e III, apenas."},
            {"key": "D", "text": "II e IV, apenas."},
            {"key": "E", "text": "V, apenas."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV — TRT-13 2022). No comando 1, para a linha única de X, a subconsulta correlacionada encontra x2.A = X.A (verdadeiro), logo EXISTS é TRUE e a linha É deletada (II correta). "
            "No comando 2, como a subconsulta encontra correspondência, NOT EXISTS é FALSE e nenhuma linha é deletada (III correta)."
        ),
        "fgv_tip": "Em SQL na FGV, EXISTS retorna TRUE se a subconsulta devolver ao menos 1 linha (independente dos valores das colunas).",
    },
    {
        "subject_slug": "bancos-de-dados",
        "topic_tag": "Transações ACID",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2024,
        "cargo": "Analista de TI",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Considerando as propriedades ACID de uma transação que contém diversas operações de atualização de dados em um banco relacional, "
            "o mecanismo automático do SGBD responsável por garantir que modificações parciais sejam completamente descartadas e revertidas em caso de falha "
            "baseia-se na propriedade de:"
        ),
        "options": [
            {"key": "A", "text": "Atomicidade."},
            {"key": "B", "text": "Consistência."},
            {"key": "C", "text": "Isolamento."},
            {"key": "D", "text": "Durabilidade."},
            {"key": "E", "text": "Persistência."},
        ],
        "correct_key": "A",
        "explanation": (
            "Gabarito: A (FGV 2024). A Atomicidade ('tudo ou nada') garante que ou todas as operações da transação são efetivadas (COMMIT) ou nenhuma é aplicada (ROLLBACK em caso de falha). "
            "B) Consistência garante integridade das regras/constraints. C) Isolamento evita interferência entre transações concorrentes. D) Durabilidade garante persistência após COMMIT. E) Não compõe ACID."
        ),
        "fgv_tip": "ACID na FGV: Atomicidade = tudo ou nada (Rollback); Durabilidade = sobrevive a queda após Commit.",
    },
    {
        "subject_slug": "engenharia-software",
        "topic_tag": "Scrum e Metodologias Ágeis",
        "banca": "FGV",
        "orgao": "TJ-MS (Prova Real)",
        "year": 2024,
        "cargo": "Analista de Sistemas Computacionais",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "No framework ágil Scrum, o Scrum Master, como facilitador do processo, pode colaborar com o Product Owner de diversas maneiras, incluindo:"
        ),
        "options": [
            {"key": "A", "text": "gerenciar o backlog do produto diretamente, definindo e reescrevendo as histórias de usuário quando o Product Owner estiver sobrecarregado."},
            {"key": "B", "text": "conduzir as estimativas de esforço técnico e atribuir as tarefas diárias de desenvolvimento aos membros da equipe."},
            {"key": "C", "text": "ajudar a encontrar técnicas para uma definição eficaz de meta do produto e gerenciamento do Product Backlog, bem como facilitar o entendimento do planejamento empírico."},
            {"key": "D", "text": "atuar como gerente de projetos tradicional, cobrando prazos rigorosos e avaliando o desempenho individual dos desenvolvedores."},
            {"key": "E", "text": "decidir unilateralmente quais itens do Product Backlog serão cortados caso a equipe não consiga finalizar o escopo da Sprint."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV — TJ-MS 2024). Conforme o Scrum Guide 2020, o Scrum Master serve ao Product Owner ajudando a encontrar técnicas para definição eficaz da Meta do Produto e gestão do Product Backlog, "
            "além de facilitar o planejamento empírico. "
            "A) Erro: gerenciar o backlog é responsabilidade exclusiva do PO. B e D) Erro: Scrum não tem comando-e-controle. E) Erro: escopo é negociado com o PO e Developers."
        ),
        "fgv_tip": "A FGV cobra a literalidade do Scrum Guide 2020 sobre como o Scrum Master serve ao PO, aos Developers e à Organização.",
    },
    {
        "subject_slug": "engenharia-software",
        "topic_tag": "UML e Modelagem",
        "banca": "FGV",
        "orgao": "INPE / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Analista em C&T - Sistemas",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Durante a fase de projeto detalhado em UML, os desenvolvedores precisam mapear a ordem temporal das mensagens trocadas entre os objetos de um subsistema. "
            "O diagrama UML mais adequado para entender como os objetos interagem entre si ao longo do tempo é o:"
        ),
        "options": [
            {"key": "A", "text": "Diagrama de Classes."},
            {"key": "B", "text": "Diagrama de Sequência."},
            {"key": "C", "text": "Diagrama de Objetos."},
            {"key": "D", "text": "Diagrama de Casos de Uso."},
            {"key": "E", "text": "Diagrama de Atividades."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (FGV — INPE). O Diagrama de Sequência é um diagrama comportamental de interação que foca na ordenação temporal das mensagens trocadas entre objetos. "
            "A e C são estruturais/estáticos. D modela requisitos/atores. E modela fluxo de controle/atividades."
        ),
        "fgv_tip": "UML na FGV: Ordem temporal de mensagens = Sequência; Estrutura estática = Classes; Fluxo de processo = Atividades.",
    },
    {
        "subject_slug": "raciocinio-logico-estatistica",
        "topic_tag": "Probabilidade",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2023,
        "cargo": "Analista",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Para uma premiação, dois funcionários de uma empresa serão sorteados aleatoriamente entre quatro candidatos: dois do departamento A e dois do departamento B. "
            "A probabilidade de os dois funcionários sorteados pertencerem ao mesmo departamento é de:"
        ),
        "options": [
            {"key": "A", "text": "1/2"},
            {"key": "B", "text": "1/3"},
            {"key": "C", "text": "1/4"},
            {"key": "D", "text": "1/6"},
            {"key": "E", "text": "3/4"},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (1/3). Total de duplas possíveis: C(4,2) = (4×3)/2 = 6. "
            "Casos favoráveis (mesmo departamento): C(2,2) do depto A + C(2,2) do depto B = 1 + 1 = 2. "
            "Probabilidade = 2/6 = 1/3."
        ),
        "fgv_tip": "Em sorteios sem reposição na FGV, use Combinação C(n,k) para espaço amostral e casos favoráveis.",
    },
    {
        "subject_slug": "economia-sfn",
        "topic_tag": "Política Fiscal e Resultado Primário",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor / Economista",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "O Resultado Primário das contas do governo é um dos principais indicadores acompanhados pela política fiscal. "
            "Considerando as definições metodológicas das finanças públicas, o Resultado Primário pode ser definido como:"
        ),
        "options": [
            {"key": "A", "text": "a Receita Financeira deduzida das Despesas Financeiras líquidas de inflação."},
            {"key": "B", "text": "a diferença entre as receitas e as despesas não financeiras (ou seja, antes do pagamento de juros da dívida pública)."},
            {"key": "C", "text": "o Resultado Nominal, acrescido do total de juros nominais brutos apropriados no período."},
            {"key": "D", "text": "o saldo das Necessidades de Financiamento do Setor Público (NFSP) sob o conceito nominal, descontada a variação cambial."},
            {"key": "E", "text": "o montante total de arrecadação tributária deduzido exclusivamente dos investimentos públicos e transferências correntes."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. O Resultado Primário mede o esforço fiscal puro do governo: Receitas Não Financeiras (Primárias) menos Despesas Não Financeiras (Primárias), "
            "excluindo juros e encargos da dívida pública. O Resultado Nominal incorpora os juros nominais."
        ),
        "fgv_tip": "Fórmula clássica FGV: Resultado Nominal = Resultado Primário - Juros Nominais (ou NFSP Nominal = NFSP Primária + Juros).",
    },
    {
        "subject_slug": "afo",
        "topic_tag": "Lei de Responsabilidade Fiscal (LRF)",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2024,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Ao final de um bimestre, o Relatório Resumido da Execução Orçamentária (RREO) evidenciou que a realização da receita poderá não comportar "
            "o cumprimento das metas de resultado primário ou nominal estabelecidas no Anexo de Metas Fiscais da LDO. "
            "Nos termos do art. 9º da Lei de Responsabilidade Fiscal (LC nº 101/2000):"
        ),
        "options": [
            {"key": "A", "text": "os Poderes Executivo, Legislativo, Judiciário e o Ministério Público promoverão, por ato próprio e nos trinta dias subsequentes, limitação de empenho e movimentação financeira, segundo os critérios fixados pela LDO."},
            {"key": "B", "text": "o Poder Executivo poderá contingenciar linearmente o orçamento dos demais Poderes independentemente de critérios da LDO."},
            {"key": "C", "text": "a LRF dispensa medidas de contenção se o desequilíbrio decorrer de juros ou inflação elevados."},
            {"key": "D", "text": "a limitação de empenho incide exclusivamente sobre as despesas de pessoal do Poder Executivo."},
            {"key": "E", "text": "o ajuste fiscal recai apenas sobre operações de crédito, sem atingir dotações de despesas primárias."},
        ],
        "correct_key": "A",
        "explanation": (
            "Gabarito: A (art. 9º da LRF). Verificada ao final de um bimestre a frustração de receita que comprometa a meta fiscal, "
            "todos os Poderes e o MP promovem, por ato próprio e nos 30 dias subsequentes, a limitação de empenho e movimentação financeira conforme critérios da LDO. "
            "B) Erro: Executivo não corta unilateralmente os demais Poderes. D) Erro: despesas obrigatórias/pessoal não sofrem limitação de empenho."
        ),
        "fgv_tip": "LRF Art. 9º na FGV: prazo de 30 dias após o bimestre, por ato próprio de cada Poder/MP, conforme critérios da LDO.",
    },
    # --- LOTE 3: MAIS QUESTÕES REAIS FGV (2022-2026) & PADRÃO FGV ---
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Regência verbal e nominal",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2024,
        "cargo": "Analista / Auditor",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "O termo destacado está substituído, na expressão entre colchetes, de acordo com a norma-padrão de regência e emprego do sinal de crase, na alternativa:"
        ),
        "options": [
            {"key": "A", "text": "... abandonar redes sociais por pelo menos uma hora por dia. [renunciar às]"},
            {"key": "B", "text": "Deixar que sentidos mais amplos invadam sua percepção [interfiram à]"},
            {"key": "C", "text": "... toda vez que olhar para algo semelhante, sentirei [experimentarei à]"},
            {"key": "D", "text": "Se é da minha tribo, diminuem as chances de ataque. [escasseiam às]"},
            {"key": "E", "text": "O remédio continua sendo ler com atenção... [continua à ser]"},
        ],
        "correct_key": "A",
        "explanation": (
            "Gabarito: A (FGV 2024). 'Renunciar' admite regência transitiva indireta com preposição 'a' ('renunciar a + as redes = renunciar às'). "
            "B) Erro: 'interferir' rege preposição 'em'. C e D) Erro: 'experimentar' e 'escassear' não regem preposição 'a'. E) Erro: nunca há crase antes de verbo ('ser')."
        ),
        "fgv_tip": "Na FGV, crase antes de verbo no infinitivo ('à ser', 'à partir') é erro clássico eliminatório.",
    },
    {
        "subject_slug": "direito-administrativo",
        "topic_tag": "Poderes Administrativos",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2023,
        "cargo": "Analista / Auditor",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Determinada autarquia federal editou Portaria estabelecendo requisitos técnicos para empresas particulares. Uma empresa pediu autorização, "
            "deferida por conveniência e oportunidade, mas depois descumpriu condições e recebeu multa após processo administrativo. "
            "À luz dos poderes administrativos e do ciclo do poder de polícia, assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "A aplicação da multa constitui fase do poder de polícia e pode ocorrer mesmo sem prévia previsão legal específica para a conduta."},
            {"key": "B", "text": "O deferimento da autorização configura ato administrativo vinculado."},
            {"key": "C", "text": "A edição da Portaria estabelecendo requisitos gerais e abstratos corresponde à fase de ordem/legislação, integrando o ciclo do poder de polícia."},
            {"key": "D", "text": "A fiscalização realizada pela autarquia possui natureza exclusivamente punitiva."},
            {"key": "E", "text": "A autorização gera direito adquirido à permanência na atividade, impedindo revogação sem decisão judicial."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C. O ciclo do poder de polícia possui 4 fases: Ordem/Legislação (normas gerais), Consentimento (autorização/licença), Fiscalização (preventiva/repressiva) e Sanção (multa/interdição). "
            "A) Erro: sanção exige previsão legal estrita. B) Erro: autorização é ato discricionário e precário (licença é que é vinculada). D) Erro: fiscalização é também preventiva. E) Erro: ato precário não gera direito adquirido."
        ),
        "fgv_tip": "Ciclo de Polícia na FGV: Ordem -> Consentimento -> Fiscalização -> Sanção. Autorização = discricionária/precária; Licença = vinculada.",
    },
    {
        "subject_slug": "direito-constitucional",
        "topic_tag": "Direitos e Garantias Fundamentais",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2024,
        "cargo": "Analista / Procurador",
        "difficulty": "Difícil",
        "is_real": True,
        "statement": (
            "Em harmonia com a ordem constitucional vigente e a jurisprudência vinculante do Supremo Tribunal Federal (STF) sobre direitos e garantias fundamentais, "
            "é correto afirmar que:"
        ),
        "options": [
            {"key": "A", "text": "é objetiva a responsabilidade civil do Estado por profissional da imprensa ferido por policiais em manifestações, aplicando-se de forma absoluta a excludente da culpa exclusiva da vítima sem análise fática."},
            {"key": "B", "text": "é constitucional o ingresso de agentes públicos em universidades para apreensão de materiais motivada pela manifestação de ideias de professores e alunos."},
            {"key": "C", "text": "a obrigatoriedade de vacinação pode ser afastada pelos pais com base estritamente em convicções filosóficas, religiosas ou morais."},
            {"key": "D", "text": "pacientes maiores e capazes não têm direito de recusar transfusão de sangue por convicção religiosa."},
            {"key": "E", "text": "a veiculação prévia de informação na internet ou em redes sociais comunicando manifestação não substitui a exigência constitucional de aviso prévio à autoridade competente."},
        ],
        "correct_key": "E",
        "explanation": (
            "Gabarito: E (STF, RE 848265 / Tema 455). A exigência de aviso prévio para o direito de reunião (art. 5º, XVI, CF/88) visa evitar coincidência de locais e organizar o espaço público; "
            "postagens genéricas em redes sociais não suprem o aviso formal. "
            "B) Erro: ADPF 624 veda censura/coação em universidades. C) Erro: Tema 1103 não permite escusa filosófica contra vacinação obrigatória. D) Erro: STF reconhece autonomia de paciente maior e capaz."
        ),
        "fgv_tip": "FGV cobra muito Teses de Repercussão Geral do STF em Direitos Fundamentais (art. 5º da CF/88).",
    },
    {
        "subject_slug": "gestao-governanca-ti",
        "topic_tag": "COBIT e ITIL",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2023,
        "cargo": "Analista de TI",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Com relação aos modelos de referência COBIT e ITIL aplicados à Gestão e Governança de TI, analise as afirmativas:\n"
            "I. O COBIT preconiza o alinhamento estratégico entre as operações de TI e os objetivos da empresa, além da entrega de valor aos negócios.\n"
            "II. Os objetivos de negócio devem prevalecer sobre regras estritas de controle quando estas inviabilizam resultados pretendidos, prevendo exceções auditadas.\n"
            "III. O COBIT focaliza detalhadamente operações rotineiras de infraestrutura e não guarda complementaridade com o ITIL.\n"
            "Assinale:"
        ),
        "options": [
            {"key": "A", "text": "se apenas a afirmativa I estiver correta."},
            {"key": "B", "text": "se apenas a afirmativa II estiver correta."},
            {"key": "C", "text": "se apenas as afirmativas I e II estiverem corretas."},
            {"key": "D", "text": "se apenas as afirmativas II e III estiverem corretas."},
            {"key": "E", "text": "se todas as afirmativas estiverem corretas."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (I e II corretas). O COBIT foca em Governança/Gestão estratégica e entrega de valor (I correta) e subordina controles aos objetivos de negócio (II correta). "
            "A III está errada porque COBIT e ITIL são complementares (COBIT = o quê/governança; ITIL = como/gerenciamento de serviços operacionais)."
        ),
        "fgv_tip": "Na FGV, COBIT, ITIL e PMBOK são sempre tratados como complementares, nunca excludentes.",
    },
    {
        "subject_slug": "infraestrutura-ti",
        "topic_tag": "Redes TCP/IP e DNS",
        "banca": "FGV",
        "orgao": "AL-RO / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Técnico em Informática",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Um usuário reclama que, ao digitar 'www.google.com' no navegador, a página não carrega. "
            "No entanto, ao digitar o endereço IP '142.250.218.206', o site abre normalmente. "
            "O componente da pilha TCP/IP mais provável de estar com problemas é:"
        ),
        "options": [
            {"key": "A", "text": "o protocolo HTTP na camada de Aplicação."},
            {"key": "B", "text": "o protocolo TCP na camada de Transporte."},
            {"key": "C", "text": "o protocolo IP na camada de Rede."},
            {"key": "D", "text": "o servidor DNS na resolução de nomes."},
            {"key": "E", "text": "o servidor DHCP na atribuição de IP."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D (FGV — AL-RO 2026). Como o acesso direto via endereço IP funcionou, HTTP (aplicação), TCP (transporte), IP (rede) e DHCP estão operantes. "
            "A falha está exclusivamente na resolução do nome de domínio para IP, função do servidor DNS."
        ),
        "fgv_tip": "Diagnóstico clássico FGV: abre por IP mas não por nome = falha de DNS (porta 53 UDP/TCP).",
    },
    {
        "subject_slug": "ciencia-de-dados",
        "topic_tag": "Deep Learning e Machine Learning",
        "banca": "FGV",
        "orgao": "TCE-PE / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Auditor de Controle Externo - TI",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Um Tribunal de Contas avalia o uso de uma rede neural profunda para analisar registros de contratações públicas. Analise as afirmativas:\n"
            "I. Em deep learning, o termo 'profunda' relaciona-se à existência de múltiplas camadas intermediárias de processamento na rede neural.\n"
            "II. O simples aumento do número de camadas garante que a rede neural profunda sempre apresentará resultado superior, independentemente dos dados.\n"
            "III. Uma rede neural profunda pode ser usada em tarefa de machine learning supervisionado, desde que o treinamento utilize dados com resultados previamente conhecidos.\n"
            "Está correto o que se afirma em:"
        ),
        "options": [
            {"key": "A", "text": "I, apenas."},
            {"key": "B", "text": "I e II, apenas."},
            {"key": "C", "text": "I e III, apenas."},
            {"key": "D", "text": "II e III, apenas."},
            {"key": "E", "text": "I, II e III."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV — TCE-PE 2026). Item I correto: 'deep' indica múltiplas camadas ocultas. "
            "Item II incorreto: mais camadas sem dados/regularização podem causar overfitting e vanishing gradient. "
            "Item III correto: redes profundas são amplamente usadas em aprendizado supervisionado (dados rotulados)."
        ),
        "fgv_tip": "Na FGV, desconfie de palavras absolutas como 'sempre apresentará resultado superior' ou 'independentemente dos dados'.",
    },
    {
        "subject_slug": "casp",
        "topic_tag": "Balanço Orçamentário e Restos a Pagar",
        "banca": "FGV",
        "orgao": "Nittrans / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Analista / Técnico",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "O Balanço Orçamentário é composto por Quadro Principal, Quadro da Execução dos Restos a Pagar Não Processados (RPNP) "
            "e Quadro da Execução dos Restos a Pagar Processados (RPP), conforme o MCASP. "
            "Comparando os dois quadros de Restos a Pagar, verifica-se que o quadro de RPP NÃO possui a coluna:"
        ),
        "options": [
            {"key": "A", "text": "Pagos."},
            {"key": "B", "text": "Liquidados."},
            {"key": "C", "text": "Cancelados."},
            {"key": "D", "text": "Saldo a Pagar."},
            {"key": "E", "text": "Inscritos em Exercícios Anteriores."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (FGV — Nittrans 2025). Restos a Pagar Processados (RPP) são despesas que JÁ foram liquidadas no exercício anterior e ficaram pendentes apenas de pagamento. "
            "Portanto, não existe coluna 'Liquidados' no quadro de RPP (apenas no de RPNP)."
        ),
        "fgv_tip": "RPP = já liquidado (falta só pagar). RPNP = empenhado, mas ainda não liquidado.",
    },
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Concordância verbal e nominal",
        "banca": "FGV",
        "orgao": "FGV (Padrão)",
        "year": 2023,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Considere o período: 'A equipe técnica apresentou à diretoria novos relatórios que implicarão revisões profundas nas metas da empresa, "
            "visto que constatou-se graves distorções orçamentárias.' Sobre a análise gramatical do trecho, é correto afirmar que:"
        ),
        "options": [
            {"key": "A", "text": "A crase em 'à diretoria' é facultativa independentemente da regência do verbo 'apresentar'."},
            {"key": "B", "text": "O verbo 'implicarão' exige preposição 'em' no sentido de acarretar."},
            {"key": "C", "text": "O verbo 'constatou-se' está corretamente flexionado no singular por se tratar de sujeito indeterminado."},
            {"key": "D", "text": "O termo 'graves distorções orçamentárias' funciona como sujeito paciente do verbo 'constatou-se', tornando obrigatório o plural ('constataram-se')."},
            {"key": "E", "text": "Substituindo 'novos relatórios' por 'uma nova pauta', o verbo 'implicarão' passa a exigir crase."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D. Em 'constataram-se graves distorções', 'constatar' é VTD e 'se' é partícula apassivadora. "
            "O termo 'graves distorções orçamentárias' é sujeito paciente plural, exigindo concordância verbal no plural ('constataram-se'). "
            "B) Erro: 'implicar' (acarretar) é VTD na norma culta, sem preposição 'em'."
        ),
        "fgv_tip": "VTD + 'se' (partícula apassivadora) concorda com o sujeito paciente! VTI + 'se' (índice de indeterminação) fica na 3ª pessoa do singular.",
    },
    {
        "subject_slug": "direito-administrativo",
        "topic_tag": "Licitações e Contratos (Lei 14.133/2021)",
        "banca": "FGV",
        "orgao": "FGV (Padrão)",
        "year": 2024,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Uma sociedade empresária uniu-se a concorrentes em cartel para fraudar licitação regida pela Lei nº 14.133/2021, com auxílio de agente público. "
            "Considerando a Lei nº 14.133/2021 e a Lei de Improbidade Administrativa (Lei nº 8.429/1992, alterada pela Lei nº 14.230/2021), assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "A caracterização de improbidade administrativa prescinde de dolo, bastando culpa grave."},
            {"key": "B", "text": "A fraude ao caráter competitivo constitui infração administrativa na Lei nº 14.133/2021 e pode configurar ato de improbidade, exigindo-se para este a comprovação de dolo específico."},
            {"key": "C", "text": "As sanções de impedimento de licitar na Lei nº 14.133/2021 têm natureza penal e competência exclusiva do Judiciário."},
            {"key": "D", "text": "A responsabilidade civil por improbidade tornou-se objetiva após a Lei nº 14.230/2021."},
            {"key": "E", "text": "A inexecução culposa de contrato administrativo configura automaticamente improbidade administrativa."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. A Lei nº 14.230/2021 extinguiu a improbidade culposa, exigindo dolo específico (vontade livre e consciente de alcançar o resultado ilícito, art. 1º, § 1º). "
            "Na Lei nº 14.133/2021, fraudar licitação é infração administrativa grave passível de declaração de inidoneidade aplicada pela própria Administração."
        ),
        "fgv_tip": "Pós-Lei 14.230/2021 na FGV: não existe improbidade culposa! Sempre exige dolo específico.",
    },
    {
        "subject_slug": "administracao-geral-publica",
        "topic_tag": "Gestão da Qualidade e PDCA",
        "banca": "FGV",
        "orgao": "Auditor BACEN (Padrão FGV)",
        "year": 2024,
        "cargo": "Auditor",
        "difficulty": "Fácil",
        "is_real": False,
        "statement": (
            "Na gestão por processos e melhoria contínua no setor público, o ciclo PDCA é amplamente utilizado. "
            "A etapa responsável por comparar os resultados alcançados com as metas planejadas e identificar desvios corresponde à fase:"
        ),
        "options": [
            {"key": "A", "text": "Plan (Planejar)."},
            {"key": "B", "text": "Do (Executar)."},
            {"key": "C", "text": "Check (Verificar/Checar)."},
            {"key": "D", "text": "Act (Agir corretivamente)."},
            {"key": "E", "text": "Control (Controlar burocraticamente)."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C. No ciclo PDCA: Plan (definir metas/métodos), Do (executar e coletar dados), Check (verificar/comparar resultados com metas) e Act (agir corretivamente ou padronizar)."
        ),
        "fgv_tip": "Não confunda Check (medir/comparar desvios) com Act (corrigir desvios ou padronizar o processo).",
    },
    {
        "subject_slug": "seguranca-informacao",
        "topic_tag": "LGPD e Proteção de Dados",
        "banca": "FGV",
        "orgao": "Auditor TI (Padrão FGV)",
        "year": 2024,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Nos termos da Lei Geral de Proteção de Dados (Lei nº 13.709/2018 - LGPD), no âmbito de tratamento de dados pessoais pelo Poder Público "
            "para execução de políticas públicas previstas em leis e regulamentos:"
        ),
        "options": [
            {"key": "A", "text": "O consentimento do titular é sempre indispensável, mesmo quando há previsão legal para a política pública."},
            {"key": "B", "text": "A dispensa de consentimento por cumprimento de obrigação legal ou execução de política pública não exime o controlador de observar os princípios da finalidade, adequação, necessidade e transparência."},
            {"key": "C", "text": "Órgãos públicos estão isentos da indicação de Encarregado pelo Tratamento de Dados Pessoais (DPO)."},
            {"key": "D", "text": "Dados anonimizados são considerados dados pessoais sensíveis para todos os efeitos da lei."},
            {"key": "E", "text": "A ANPD não possui competência para solicitar relatório de impacto à proteção de dados (RIPD) ao Poder Público."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (arts. 6º, 7º, III e 23 da LGPD). Mesmo quando o consentimento é dispensado (execução de políticas públicas/obrigação legal), "
            "o tratamento deve respeitar todos os princípios do art. 6º e dar publicidade/transparência. "
            "C) Erro: art. 23, III exige indicação de encarregado. D) Erro: dado anonimizado não é considerado dado pessoal (art. 12)."
        ),
        "fgv_tip": "LGPD na FGV: ausência de consentimento NÃO significa ausência de regras (princípios, transparência e segurança continuam obrigatórios).",
    },
    {
        "subject_slug": "tecnologia-informacao-geral",
        "topic_tag": "Microsserviços e Mensageria",
        "banca": "FGV",
        "orgao": "Auditor TI BACEN (Padrão FGV)",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Em arquiteturas distribuídas de alta criticidade (como sistemas de liquidação e pagamentos instantâneos), "
            "a comunicação assíncrona via brokers de mensageria (ex.: Apache Kafka / RabbitMQ) é adotada principalmente para:"
        ),
        "options": [
            {"key": "A", "text": "garantir acoplamento temporal rígido entre produtor e consumidor, bloqueando o produtor até a resposta síncrona."},
            {"key": "B", "text": "promover desacoplamento entre serviços, absorver picos de carga (buffering) e aumentar a resiliência a falhas temporárias de consumidores."},
            {"key": "C", "text": "eliminar a necessidade de idempotência nos consumidores, pois redes distribuídas garantem entrega exactly-once sem esforço da aplicação."},
            {"key": "D", "text": "substituir integralmente bancos de dados relacionais em transações ACID locais."},
            {"key": "E", "text": "impedir o escalonamento horizontal dos serviços consumidores."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. Mensageria assíncrona desacopla produtor e consumidor (espacial e temporalmente), amortece picos de tráfego e garante resiliência caso um consumidor fique indisponível. "
            "C) Erro: consumidores devem ser idempotentes devido a semântica at-least-once/duplicidades."
        ),
        "fgv_tip": "Arquitetura distribuída na FGV: mensageria = desacoplamento + resiliência + idempotência no consumidor.",
    },
    {
        "subject_slug": "economia-sfn",
        "topic_tag": "Pix, Open Finance e Meios de Pagamento",
        "banca": "FGV",
        "orgao": "Auditor BACEN (Padrão FGV)",
        "year": 2025,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Sobre o ecossistema de pagamentos instantâneos (Pix) e o Open Finance regulados pelo Banco Central do Brasil, assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "O Sistema de Pagamentos Instantâneos (SPI) opera apenas em dias úteis em horário bancário comercial."},
            {"key": "B", "text": "No Open Finance, o compartilhamento de dados cadastrais e transacionais dos clientes ocorre independentemente do consentimento prévio do titular."},
            {"key": "C", "text": "O Pix permite transferências e pagamentos em regime 24/7 com liquidação em tempo real pelo SPI e identificação simplificada por chaves no DICT."},
            {"key": "D", "text": "O DICT (Diretório de Identificadores de Contas Transacionais) é operado por empresas privadas sem supervisão do BACEN."},
            {"key": "E", "text": "O Open Finance impede a atuação de iniciadores de transação de pagamento (ITP)."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C. O Pix opera 24x7x365 com liquidação bruta em tempo real no SPI (infraestrutura centralizada do BACEN) e resolução de chaves no DICT. "
            "B) Erro: Open Finance exige consentimento expresso, prévio, por finalidade e prazo determinado pelo cliente."
        ),
        "fgv_tip": "Componentes do Pix no BACEN: SPI (liquidação em tempo real) e DICT (base de chaves Pix).",
    },
    {
        "subject_slug": "prova-discursiva-atualidades",
        "topic_tag": "Drex, IA no Setor Público e Discursiva",
        "banca": "FGV",
        "orgao": "Auditor BACEN (Padrão FGV)",
        "year": 2025,
        "cargo": "Auditor",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Em uma prova discursiva da FGV sobre inovação financeira e o papel do Banco Central (Drex — Real Digital), "
            "qual característica técnica e regulatória distingue corretamente o Drex de criptoativos descentralizados sem lastro (como o Bitcoin)?"
        ),
        "options": [
            {"key": "A", "text": "O Drex possui emissão descentralizada por mineração Proof-of-Work aberta e sem controle do Estado."},
            {"key": "B", "text": "O Drex é uma Moeda Digital de Banco Central (CBDC) emitida pelo BACEN, com paridade 1:1 com o Real e ambiente permissionado regulado."},
            {"key": "C", "text": "O Drex substitui integralmente o papel-moeda e extingue os bancos comerciais."},
            {"key": "D", "text": "O Drex não suporta contratos inteligentes (smart contracts) ou liquidação programável."},
            {"key": "E", "text": "O Drex tem cotação flutuante em relação ao Real físico."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. O Drex é a CBDC brasileira (moeda soberana emitida pelo BACEN em DLT permissionada), com paridade 1:1 com o Real, "
            "suporte a smart contracts e intermediação por instituições reguladas (não desintermedia os bancos)."
        ),
        "fgv_tip": "Para discursivas BACEN: Drex = CBDC atacado/tokenização, paridade 1:1, DLT permissionada, privacidade + conformidade (LGPD/sigilo bancário).",
    },
    # --- LOTE 4: EXPANSÃO ÚLTIMOS 3 ANOS (2024-2026) ---
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Compreensão e interpretação de textos",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2024,
        "cargo": "Analista / Auditor",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Leia o texto (G. Duvivier): 'Fernweh: os alemães têm uma palavra pro desejo de ir pra longe. Mas aí é fácil. "
            "Os alemães têm palavra pra tudo. Por um motivo. É facílimo fazer palavra em alemão. Basta aglomerar uma frase inteira, sem espaços. "
            "O alemão tem uma palavra pra associação de funcionários subordinados ao chefe de administração dos serviços elétricos de vapor do Danúbio: "
            "\"Donaudampfschifffahrselektrizitätenhauptbetriebswerkbauunterbeamtengesellschaft\". (...) Custava botar espaço? Toda palavra alemã parece uma hashtag.'\n"
            "A ironia do texto é construída principalmente pela tensão entre:"
        ),
        "options": [
            {"key": "A", "text": "a precisão atribuída ao vocabulário alemão e a impossibilidade de traduzir suas palavras para outros idiomas."},
            {"key": "B", "text": "a suposta facilidade de formar palavras e a extensão visual do exemplo, comparado a uma hashtag."},
            {"key": "C", "text": "o desejo de viajar expresso por 'Fernweh' e a referência posterior a uma associação de funcionários públicos."},
            {"key": "D", "text": "a formalidade das palavras alemãs e o registro coloquial empregado para explicar seus significados em português."},
            {"key": "E", "text": "a formação histórica dos compostos alemães e sua posterior incorporação à linguagem utilizada nas redes sociais."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (FGV). O autor ironiza afirmando que 'é facílimo fazer palavra em alemão', mas logo em seguida apresenta um vocábulo gigantesco sem espaços, "
            "comparando-o humoristicamente a uma hashtag."
        ),
        "fgv_tip": "Em interpretação de crônicas na FGV, identifique o contraste entre o que o autor afirma literalmente ('é facílimo') e o exemplo exagerado que desmonta a afirmação.",
    },
    {
        "subject_slug": "controle-e-auditoria",
        "topic_tag": "Auditoria de Conformidade",
        "banca": "FGV",
        "orgao": "CGE-SP / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Auditor Estadual de Controle",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Durante o planejamento de uma auditoria de conformidade sobre o contrato nº 123 (aquisição de computadores para unidades de saúde), "
            "o auditor formulou a questão de auditoria: 'Houve registro da qualidade e quantidade dos bens objeto de pactuação?' "
            "Para responder a essa questão, a equipe deve planejar procedimentos voltados prioritariamente para:"
        ),
        "options": [
            {"key": "A", "text": "emitir opinião formal sobre a fidedignidade do Balanço Patrimonial da Secretaria de Saúde."},
            {"key": "B", "text": "verificar os registros de recebimento, termos de Aceite Definitivo ou recibos de entrega emitidos pelos almoxarifados, confrontando-os com notas fiscais e exigências do edital/contrato."},
            {"key": "C", "text": "avaliar exclusivamente a economicidade e a eficiência alocativa da contratação centralizada."},
            {"key": "D", "text": "apurar responsabilidades civis dos fornecedores mediante instauração imediata de Tomada de Contas Especial punitiva."},
            {"key": "E", "text": "atestar a legalidade da fase interna da licitação e da estimativa de preços."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (FGV — CGE-SP). Para verificar o registro de qualidade e quantidade na execução contratual, o auditor examina termos de recebimento provisório/definitivo, "
            "recibos de almoxarifado e notas fiscais em confronto com as especificações do contrato. A) Auditoria financeira; C) Auditoria operacional."
        ),
        "fgv_tip": "Na FGV, alinhe sempre o procedimento de auditoria diretamente à Questão de Auditoria formulada na matriz de planejamento.",
    },
    {
        "subject_slug": "bancos-de-dados",
        "topic_tag": "Modelagem Conceitual, Lógica e Física",
        "banca": "FGV",
        "orgao": "TJ-RJ / FGV (Prova Real)",
        "year": 2024,
        "cargo": "Analista de Sistemas",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Com relação às fases de projeto de um banco de dados relacional, classifique em V ou F:\n"
            "( ) O modelo conceitual (ex.: DER) captura requisitos de dados de forma independente de SGBD específico ou detalhes físicos.\n"
            "( ) O projeto lógico traduz o modelo conceitual para o modelo suportado pelo SGBD (ex.: relacional), definindo tabelas, colunas, PKs e FKs, sem foco em otimização física.\n"
            "( ) No projeto físico, especificam-se estruturas de armazenamento e caminhos de acesso (índices/arquivos) para desempenho, sem alterar a semântica do modelo lógico.\n"
            "Sequência correta:"
        ),
        "options": [
            {"key": "A", "text": "V – V – V"},
            {"key": "B", "text": "V – F – V"},
            {"key": "C", "text": "F – V – F"},
            {"key": "D", "text": "F – F – V"},
            {"key": "E", "text": "V – V – F"},
        ],
        "correct_key": "A",
        "explanation": (
            "Gabarito: A (V – V – V) (FGV — TJ-RJ). Conceitual = abstração independente de SGBD (DER); Lógico = esquema relacional (tabelas, PK, FK); "
            "Físico = armazenamento, índices e particionamento para desempenho."
        ),
        "fgv_tip": "Três níveis de projeto de BD na FGV: Conceitual (DER, sem SGBD) -> Lógico (Relacional, com PK/FK) -> Físico (Índices/Storage).",
    },
    {
        "subject_slug": "economia-sfn",
        "topic_tag": "Macroeconomia e Modelo IS-LM",
        "banca": "FGV",
        "orgao": "Câmara dos Deputados / FGV (Prova Real)",
        "year": 2024,
        "cargo": "Consultor Legislativo",
        "difficulty": "Difícil",
        "is_real": True,
        "statement": (
            "Num país com processo inflacionário, o Banco Central implementa política monetária contracionista. Em economia fechada no modelo IS-LM, avalie (V/F):\n"
            "( ) A política monetária contracionista resulta em taxas de juros mais baixas, estimulando investimentos.\n"
            "( ) A curva LM se desloca para a esquerda, refletindo redução na oferta real de moeda, elevando juros e desestimulando investimento e consumo.\n"
            "( ) A curva IS se desloca para a direita devido ao aumento da taxa de juros.\n"
            "( ) A política gera obrigatoriamente valorização cambial pelo diferencial de inflação.\n"
            "Sequência correta:"
        ),
        "options": [
            {"key": "A", "text": "V – V – V – F"},
            {"key": "B", "text": "F – V – F – V"},
            {"key": "C", "text": "F – V – F – F"},
            {"key": "D", "text": "V – F – V – F"},
            {"key": "E", "text": "F – F – F – V"},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (F – V – F – F) (FGV — Câmara). 1) Falso: contração monetária ELEVA juros. "
            "2) Verdadeiro: menor oferta real de moeda desloca LM para a esquerda, subindo juros e reduzindo produto. "
            "3) Falso: juros não deslocam a IS (movem ao longo da IS). 4) Falso: economia fechada não tem câmbio."
        ),
        "fgv_tip": "IS-LM na FGV: Política Monetária desloca LM; Política Fiscal desloca IS. Economia fechada = sem efeito cambial.",
    },
    {
        "subject_slug": "direito-administrativo",
        "topic_tag": "Licitações e Contratos (Lei 14.133/2021)",
        "banca": "FGV",
        "orgao": "FGV (Padrão)",
        "year": 2026,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Durante a fase preparatória de uma licitação de solução de TI sob a Lei nº 14.133/2021, assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "A fase preparatória é facultativa quando houver dotação orçamentária suficiente."},
            {"key": "B", "text": "O planejamento é etapa obrigatória que deve compatibilizar-se com o plano de contratações anual (quando elaborado) e com as leis orçamentárias, abarcando considerações técnicas, mercadológicas e de gestão de riscos."},
            {"key": "C", "text": "Os atos da fase preparatória dispensam motivação por serem internos."},
            {"key": "D", "text": "A existência de recursos financeiros afasta a exigência de Estudo Técnico Preliminar (ETP)."},
            {"key": "E", "text": "O Documento de Formalização de Demanda (DFD) é exigido apenas em licitações de grande vulto."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (arts. 11 e 18 da Lei nº 14.133/2021). A fase preparatória é caracterizada pelo planejamento obrigatório, alinhado ao PCA e às leis orçamentárias, "
            "incluindo análise técnica, mercadológica e gestão de riscos."
        ),
        "fgv_tip": "Lei 14.133/2021 na FGV: DFD inicia a demanda -> ETP avalia viabilidade/soluções -> TR/Edital define contratação.",
    },
    {
        "subject_slug": "seguranca-informacao",
        "topic_tag": "Criptografia, TLS e WAF",
        "banca": "FGV",
        "orgao": "Auditor TI (Padrão FGV)",
        "year": 2025,
        "cargo": "Auditor de TI",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Um órgão federal implementou aplicação web crítica e busca proteção contra ataques em cabeçalhos HTTP (ex.: SQL Injection) além de sigilo em trânsito. "
            "Sobre as tecnologias defensivas aplicáveis, assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "O protocolo TLS substitui integralmente firewalls de aplicação por cifrar pacotes IP."},
            {"key": "B", "text": "A combinação de WAF (Web Application Firewall) com TLS/SSL é adequada, pois o WAF inspeciona tráfego HTTP contra ataques à aplicação enquanto o TLS garante confidencialidade e integridade em trânsito."},
            {"key": "C", "text": "O TLS 1.3 eliminou criptografia assimétrica no handshake, usando apenas chaves simétricas estáticas."},
            {"key": "D", "text": "Um firewall Stateful tradicional de perímetro bloqueia nativamente SQL Injection dentro de payloads HTTPS cifrados."},
            {"key": "E", "text": "HTTPS com TLS dispensa certificados digitais X.509, autenticando por endereço MAC."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B. TLS protege o canal em trânsito (confidencialidade/integridade), mas não inspeciona payloads maliciosos HTTP; "
            "o WAF atua na camada 7 (HTTP) para mitigar SQLi, XSS e bypass de autenticação."
        ),
        "fgv_tip": "Firewall de rede (L3/L4) != WAF (L7 HTTP) != TLS (criptografia de canal).",
    },
    {
        "subject_slug": "raciocinio-logico-estatistica",
        "topic_tag": "Equivalência Lógica",
        "banca": "FGV",
        "orgao": "FGV (Padrão)",
        "year": 2025,
        "cargo": "Analista / Auditor",
        "difficulty": "Fácil",
        "is_real": False,
        "statement": (
            "Considere a proposição: 'Se o candidato estuda com foco, então ele é aprovado no concurso.' "
            "Assinale a alternativa que apresenta uma proposição logicamente equivalente usando disjunção:"
        ),
        "options": [
            {"key": "A", "text": "O candidato estuda com foco e é aprovado no concurso."},
            {"key": "B", "text": "O candidato estuda com foco e não é aprovado no concurso."},
            {"key": "C", "text": "Se o candidato é aprovado no concurso, então ele estuda com foco."},
            {"key": "D", "text": "O candidato não estuda com foco ou ele é aprovado no concurso."},
            {"key": "E", "text": "Se o candidato não estuda com foco, então ele não é aprovado no concurso."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D. Pela equivalência da condicional (P -> Q ≡ ~P ∨ Q), nega-se a primeira parte ('não estuda com foco'), troca-se por 'ou' e mantém-se a segunda ('é aprovado')."
        ),
        "fgv_tip": "As 2 equivalências de P -> Q na FGV: ~Q -> ~P (contrapositiva) e ~P ∨ Q (regra do NE-CESSÁRIO).",
    },
    {
        "subject_slug": "raciocinio-logico-estatistica",
        "topic_tag": "Estatística Descritiva (Média e Variância)",
        "banca": "FGV",
        "orgao": "FGV (Padrão)",
        "year": 2025,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Seja X uma variável aleatória com média igual a 10 e variância igual a 4. "
            "Criando-se a variável Y = 2X + 5, a soma dos valores da nova média e da nova variância de Y é igual a:"
        ),
        "options": [
            {"key": "A", "text": "29"},
            {"key": "B", "text": "34"},
            {"key": "C", "text": "41"},
            {"key": "D", "text": "45"},
            {"key": "E", "text": "52"},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (41). Nova média: E(Y) = 2×10 + 5 = 25. "
            "Nova variância (constante +5 não altera dispersão, fator 2 vai ao quadrado): Var(Y) = 2² × 4 = 16. "
            "Soma: 25 + 16 = 41."
        ),
        "fgv_tip": "Transformação linear Y = aX + b na FGV: Média = a·μ + b; Variância = a²·σ²; Desvio-padrão = |a|·σ.",
    },
    {
        "subject_slug": "afo",
        "topic_tag": "PPA, LDO e LOA",
        "banca": "FGV",
        "orgao": "FGV (Padrão)",
        "year": 2025,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": False,
        "statement": (
            "Sobre a integração entre PPA, LDO e LOA na CF/88, analise:\n"
            "I. O PPA estabelece, de forma regionalizada, diretrizes, objetivos e metas da administração para despesas de capital e programas de duração continuada.\n"
            "II. A LDO orienta a LOA, mas não possui vínculo com metas fiscais anuais.\n"
            "III. A LOA compreende os orçamentos fiscal, de investimento das estatais e da seguridade social, compatíveis com o PPA e a LDO.\n"
            "Está correto o que se afirma em:"
        ),
        "options": [
            {"key": "A", "text": "I, apenas."},
            {"key": "B", "text": "I e II, apenas."},
            {"key": "C", "text": "II e III, apenas."},
            {"key": "D", "text": "I e III, apenas."},
            {"key": "E", "text": "I, II e III."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D (I e III). Item I: art. 165, § 1º, CF/88. Item II: incorreto, pois a LDO contém obrigatoriamente o Anexo de Metas Fiscais (LRF, art. 4º, § 1º). "
            "Item III: art. 165, § 5º e § 7º, CF/88."
        ),
        "fgv_tip": "Anexo de Metas Fiscais e Anexo de Riscos Fiscais pertencem à LDO (nunca à LOA ou ao PPA).",
    },
    # --- LOTE 5: EXPANSÃO HISTÓRICA 10 ANOS (2017-2023) - QUESTÕES REAIS FGV ---
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Emprego do sinal indicativo de crase",
        "banca": "FGV",
        "orgao": "TJ-AL / FGV (Prova Real)",
        "year": 2018,
        "cargo": "Técnico Judiciário",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "'No fundo, é um problema técnico que os avanços da informática mais cedo ou mais tarde colocarão à disposição dos usuários e das autoridades.'\n"
            "O acento grave indicativo da crase empregado nesse segmento é devido ao mesmo fator da seguinte frase:"
        ),
        "options": [
            {"key": "A", "text": "À noite, todos os gatos são pardos."},
            {"key": "B", "text": "Pagar à vista é coisa rara hoje em dia."},
            {"key": "C", "text": "Entregou o livro à aluna."},
            {"key": "D", "text": "Saiu à procura da namorada."},
            {"key": "E", "text": "Ficava contente à proporção que superava os obstáculos."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV — TJ-AL 2018). Em 'colocarão à disposição' e 'entregou o livro à aluna', a crase decorre da regência verbal (preposição 'a' exigida pelo verbo) "
            "somada ao artigo definido feminino 'a'. A e B são locuções adverbiais; D é locução prepositiva; E é locução conjuntiva."
        ),
        "fgv_tip": "FGV diferencia crase por regência direta (verbo/nome + 'a' + artigo) de crase fixa em locuções (à noite, à vista, à procura de).",
    },
    {
        "subject_slug": "direito-administrativo",
        "topic_tag": "Improbidade Administrativa",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2019,
        "cargo": "Analista / Auditor",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Prefeito municipal interferiu no direcionamento de licitação de limpeza urbana para beneficiar empresa de parentes, "
            "causando expressivo prejuízo aos cofres públicos. Considerando a Lei de Improbidade Administrativa (Lei nº 8.429/1992), assinale a afirmativa correta:"
        ),
        "options": [
            {"key": "A", "text": "O direcionamento configura exclusivamente violação aos princípios, sendo vedada cumulação com prejuízo ao erário."},
            {"key": "B", "text": "A conduta de frustrar a licitude de processo licitatório com dano ao erário configura ato de improbidade administrativa que causa lesão ao erário, exigindo-se comprovação de dolo."},
            {"key": "C", "text": "A anulação do contrato pela Administração impede a propositura de Ação de Improbidade Administrativa."},
            {"key": "D", "text": "Frustrar licitação configura enriquecimento ilícito independentemente de vantagem patrimonial indevida auferida pelo agente."},
            {"key": "E", "text": "Agentes políticos têm imunidade temporária durante o mandato quanto a atos de improbidade."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (art. 10, VIII, Lei nº 8.429/92). Frustrar a licitude de processo licitatório acarretando perda patrimonial efetiva é ato de improbidade que causa lesão ao erário, "
            "exigindo elemento subjetivo doloso. C) Erro: independência das instâncias. E) Erro: agentes políticos respondem por improbidade."
        ),
        "fgv_tip": "Na LIA pela FGV: art. 9º (enriquecimento ilícito) exige vantagem indevida para o agente; art. 10 (lesão ao erário) exige dano patrimonial + dolo.",
    },
    {
        "subject_slug": "direito-constitucional",
        "topic_tag": "Poder Legislativo e Controle",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2020,
        "cargo": "Analista / Consultor",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "No sistema de freios e contrapesos previsto na Constituição Federal de 1988, assinale a opção que indica corretamente "
            "um meio de controle legislativo exercido diretamente sobre a atuação do Poder Executivo:"
        ),
        "options": [
            {"key": "A", "text": "A aprovação prévia da escolha e nomeação dos Ministros de Estado pelo Congresso Nacional."},
            {"key": "B", "text": "A autorização prévia do Congresso Nacional para todos os contratos e convênios da Administração Federal."},
            {"key": "C", "text": "A convocação do Presidente da República para prestar depoimento pessoal em Plenário."},
            {"key": "D", "text": "A sustação dos atos normativos do Poder Executivo que exorbitem do poder regulamentar ou dos limites de delegação legislativa."},
            {"key": "E", "text": "A competência exclusiva do Senado para julgar o Presidente por crime de responsabilidade sem prévia autorização da Câmara."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D (art. 49, V, CF/88). Compete exclusivamente ao Congresso Nacional sustar os atos normativos do Poder Executivo que exorbitem do poder regulamentar ou dos limites de delegação legislativa. "
            "A) Erro: Ministros de Estado são de livre nomeação. C) Erro: convoca-se Ministros de Estado (art. 50), não o Presidente. E) Erro: exige autorização de 2/3 da Câmara (art. 86)."
        ),
        "fgv_tip": "Art. 49, V da CF/88 é uma das competências exclusivas do Congresso Nacional mais cobradas pela FGV.",
    },
    {
        "subject_slug": "raciocinio-logico-estatistica",
        "topic_tag": "Teoria dos Conjuntos",
        "banca": "FGV",
        "orgao": "Pref. Salvador / FGV (Prova Real)",
        "year": 2019,
        "cargo": "Nível Superior / Técnico",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Uma pesquisa feita com 80 crianças que entraram no 1º ano mostrou que:\n"
            "• 54 alunos tomaram a vacina tríplice;\n"
            "• 52 alunos tomaram a vacina pólio;\n"
            "• 16 alunos não tomaram nenhuma das duas vacinas.\n"
            "O número de alunos que tomou as duas vacinas é:"
        ),
        "options": [
            {"key": "A", "text": "42"},
            {"key": "B", "text": "44"},
            {"key": "C", "text": "46"},
            {"key": "D", "text": "48"},
            {"key": "E", "text": "50"},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (44) (FGV — Salvador 2019). Alunos que tomaram ao menos uma vacina: 80 - 16 = 64. "
            "Pelo Princípio da Inclusão-Exclusão: n(A ∪ B) = n(A) + n(B) - n(A ∩ B) => 64 = 54 + 52 - x => x = 106 - 64 = 44."
        ),
        "fgv_tip": "Em conjuntos na FGV, subtraia primeiro quem não pertence a nenhum conjunto ('nenhuma das duas') do total antes de somar.",
    },
    {
        "subject_slug": "afo",
        "topic_tag": "Créditos Adicionais",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2021,
        "cargo": "Auditor / Analista",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Os créditos adicionais suplementares e especiais necessitam de indicação de recursos disponíveis para pagamento das despesas, nos termos do art. 43 da Lei nº 4.320/1964. "
            "Assinale a opção que indica uma fonte legítima prevista expressamente no art. 43 da referida lei:"
        ),
        "options": [
            {"key": "A", "text": "Superávit financeiro apurado em balanço patrimonial do exercício anterior."},
            {"key": "B", "text": "Criação automática de novos impostos diretos no próprio exercício sem lei específica."},
            {"key": "C", "text": "Doações condicionadas sem registro orçamentário prévio."},
            {"key": "D", "text": "Empréstimos compulsórios extraordinários sem previsão constitucional."},
            {"key": "E", "text": "Antecipação de Receita Orçamentária (ARO)."},
        ],
        "correct_key": "A",
        "explanation": (
            "Gabarito: A (art. 43, § 1º, I, Lei nº 4.320/64). São fontes para créditos suplementares e especiais: (I) superávit financeiro do exercício anterior, "
            "(II) excesso de arrecadação, (III) anulação parcial ou total de dotações orçamentárias e (IV) produto de operações de crédito autorizadas. "
            "E) Erro: ARO é operação de crédito para insuficiência de caixa, vedada como fonte de crédito adicional."
        ),
        "fgv_tip": "Decore as 4 fontes do art. 43 da Lei 4.320/64: Superávit financeiro, Excesso de arrecadação, Anulação de dotações e Operações de crédito (exceto ARO!).",
    },
    {
        "subject_slug": "engenharia-software",
        "topic_tag": "Padrões de Projeto (Design Patterns)",
        "banca": "FGV",
        "orgao": "COMPESA / FGV (Prova Real)",
        "year": 2018,
        "cargo": "Analista de Sistemas",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Relacione os padrões de projeto GoF aos seus propósitos:\n"
            "1. Mediator | 2. Observer | 3. Facade\n"
            "( ) Define dependência um-para-muitos entre objetos para notificação e atualização automática quando um objeto muda de estado.\n"
            "( ) Define interface unificada e simplificada para um conjunto de interfaces em um subsistema.\n"
            "( ) Encapsula como um conjunto de objetos interage, promovendo acoplamento fraco sem referências explícitas entre si.\n"
            "Sequência correta:"
        ),
        "options": [
            {"key": "A", "text": "2 – 3 – 1"},
            {"key": "B", "text": "2 – 1 – 3"},
            {"key": "C", "text": "3 – 2 – 1"},
            {"key": "D", "text": "1 – 2 – 3"},
            {"key": "E", "text": "3 – 1 – 2"},
        ],
        "correct_key": "A",
        "explanation": (
            "Gabarito: A (2 – 3 – 1) (FGV — COMPESA 2018). Observer = notificação automática de dependentes (2); "
            "Facade = interface simplificada para subsistema complexo (3); Mediator = centraliza comunicação reduzindo acoplamento direto (1)."
        ),
        "fgv_tip": "GoF na FGV: Facade (Estrutural, simplifica subsistema) vs. Mediator (Comportamental, centraliza interação) vs. Observer (notifica mudança de estado).",
    },
    {
        "subject_slug": "engenharia-software",
        "topic_tag": "Engenharia de Requisitos",
        "banca": "FGV",
        "orgao": "AL-RO / FGV (Prova Real)",
        "year": 2019,
        "cargo": "Analista Legislativo - TI",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Jonas, analista responsável pela elicitação de requisitos do Sistema de Acompanhamento de Processos (SAPro), "
            "constatou que os interessados citaram a segurança no controle de acesso e o tempo de resposta rápido como premissas fundamentais de qualidade. "
            "Na Engenharia de Requisitos, essas características referem-se a:"
        ),
        "options": [
            {"key": "A", "text": "Requisitos Funcionais."},
            {"key": "B", "text": "Requisitos de Domínio."},
            {"key": "C", "text": "Requisitos Não Funcionais."},
            {"key": "D", "text": "Requisitos de Usuário de Alta Prioridade."},
            {"key": "E", "text": "Requisitos de Negócio Críticos."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV — AL-RO 2019). Segurança, desempenho (tempo de resposta), usabilidade e confiabilidade são atributos de qualidade/restrições, "
            "classificados como Requisitos Não Funcionais (RNFs)."
        ),
        "fgv_tip": "Requisito Funcional = O QUE o sistema faz; Requisito Não Funcional = COMO o sistema opera (desempenho, segurança, disponibilidade).",
    },
    {
        "subject_slug": "engenharia-software",
        "topic_tag": "Testes de Software",
        "banca": "FGV",
        "orgao": "MPE-SC / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Analista em TI",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "O analista em TI Josué implementou o teste K, que consiste em determinar se a função F executa sem falhas catastróficas ou erros de compilação, "
            "servindo como verificação rápida e superficial antes de submeter o sistema a testes mais detalhados. O nome do teste K é:"
        ),
        "options": [
            {"key": "A", "text": "Teste de carga (stress testing)."},
            {"key": "B", "text": "Teste de fumaça (smoke testing)."},
            {"key": "C", "text": "Teste do sistema (system testing)."},
            {"key": "D", "text": "Teste de aceitação."},
            {"key": "E", "text": "Teste de regressão."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (FGV — MPE-SC 2022). Smoke Testing (teste de fumaça) é uma verificação rápida e superficial após um build para garantir que o software inicia e funções básicas não quebram antes de testes profundos."
        ),
        "fgv_tip": "Smoke test = verificação rápida de estabilidade do build ('se sai fumaça, nem continua os testes').",
    },
    {
        "subject_slug": "engenharia-software",
        "topic_tag": "Engenharia de Requisitos",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2021,
        "cargo": "Analista de TI",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Considerando a divisão clássica entre requisitos funcionais e não funcionais (Sommerville), assinale a alternativa que apresenta corretamente um Requisito Funcional:"
        ),
        "options": [
            {"key": "A", "text": "O software deve ser operacionalizado exclusivamente sob o sistema operacional Linux."},
            {"key": "B", "text": "O tempo de desenvolvimento do projeto não deve ultrapassar seis meses."},
            {"key": "C", "text": "O software deve emitir relatórios consolidados de compras a cada quinze dias."},
            {"key": "D", "text": "O tempo de resposta para consultas complexas não deve ultrapassar 30 segundos."},
            {"key": "E", "text": "A base de dados principal deve possuir redundância geográfica ativa."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV 2021). Emitir relatórios consolidados de compras descreve um serviço/funcionalidade direta do sistema (Requisito Funcional). "
            "A, B, D e E são restrições de ambiente, prazo, desempenho e disponibilidade (Requisitos Não Funcionais)."
        ),
        "fgv_tip": "Se descreve uma ação/serviço entregue ao usuário ('emitir relatório', 'cadastrar cliente'), é Requisito Funcional.",
    },
    {
        "subject_slug": "seguranca-informacao",
        "topic_tag": "Assinatura Digital, ICP-Brasil e ISO 27001",
        "banca": "FGV",
        "orgao": "FGV (Prova Real)",
        "year": 2022,
        "cargo": "Inspetor / Analista de TI",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Sobre assinatura digital, certificação digital e a norma ISO/IEC 27001, analise as afirmativas:\n"
            "I. A assinatura digital assegura integridade e autenticidade da autoria, além de inviabilizar o repúdio pelo signatário.\n"
            "II. O certificado digital emitido por Autoridade Certificadora credenciada vincula um par de chaves à identidade do titular na ICP-Brasil.\n"
            "III. A norma ABNT NBR ISO/IEC 27001 especifica requisitos para estabelecer, implementar, manter e melhorar um SGSI baseado em riscos.\n"
            "IV. A assinatura digital garante intrinsecamente e isoladamente a confidencialidade do documento, cifrando todo o corpo do texto.\n"
            "Está correto o que se afirma em:"
        ),
        "options": [
            {"key": "A", "text": "I e II, apenas."},
            {"key": "B", "text": "III e IV, apenas."},
            {"key": "C", "text": "I, II e III, apenas."},
            {"key": "D", "text": "II, III e IV, apenas."},
            {"key": "E", "text": "I, II, III e IV."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (I, II e III) (FGV). Itens I, II e III estão corretos. "
            "Item IV está incorreto porque a assinatura digital (cifragem do hash com a chave privada do remetente) garante autenticidade, integridade e não repúdio — NÃO confidencialidade (para sigilo, cifra-se o conteúdo com chave simétrica/pública do destinatário)."
        ),
        "fgv_tip": "Pegadinha clássica FGV: Assinatura Digital garante Autenticidade, Integridade e Não Repúdio — mas NÃO garante Confidencialidade!",
    },
    # --- LOTE 6: MAIS QUESTÕES REAIS FGV (TJ, SEFAZ, IBGE, TCE, MPE) ---
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Reescrita e Conectivos",
        "banca": "FGV",
        "orgao": "TJ / FGV (Prova Real)",
        "year": 2021,
        "cargo": "Analista / Técnico",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Na frase 'A natureza faz o homem feliz e bom, mas a sociedade o corrompe e torna-o miserável', "
            "a conjunção sublinhada ('mas') pode ser adequadamente substituída, sem alteração de sentido e correção gramatical, por:"
        ),
        "options": [
            {"key": "A", "text": "no entretanto."},
            {"key": "B", "text": "embora."},
            {"key": "C", "text": "visto que."},
            {"key": "D", "text": "portanto."},
            {"key": "E", "text": "contudo."},
        ],
        "correct_key": "E",
        "explanation": (
            "Gabarito: E (FGV). 'Mas' é conjunção coordenativa adversativa, substituível por 'contudo', 'todavia', 'entretanto' ou 'no entanto'. "
            "A) 'no entretanto' é forma inadequada. B) 'embora' é concessiva e exigiria subjuntivo. C) 'visto que' é causal. D) 'portanto' é conclusiva."
        ),
        "fgv_tip": "Adversativas na FGV: mas = porém = contudo = todavia = entretanto = no entanto (nunca 'no entretanto').",
    },
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Pontuação",
        "banca": "FGV",
        "orgao": "SEFAZ / TJ (Prova Real FGV)",
        "year": 2022,
        "cargo": "Analista / Técnico",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "A frase abaixo foi redigida sem pontuação: 'Amigo é aquele que sabe tudo a seu respeito e mesmo assim ainda gosta de você'. "
            "Assinale a alternativa que apresenta a reescrita com a pontuação adequada segundo a norma-padrão:"
        ),
        "options": [
            {"key": "A", "text": "Amigo, é aquele que sabe tudo a seu respeito, e mesmo assim, ainda gosta de você."},
            {"key": "B", "text": "Amigo é aquele que sabe tudo a seu respeito e, mesmo assim, ainda gosta de você."},
            {"key": "C", "text": "Amigo, é aquele, que sabe tudo a seu respeito e mesmo assim ainda gosta de você."},
            {"key": "D", "text": "Amigo é aquele, que sabe tudo a seu respeito, e mesmo assim ainda gosta de você."},
            {"key": "E", "text": "Amigo é aquele que sabe tudo, a seu respeito, e mesmo assim ainda gosta de você."},
        ],
        "correct_key": "B",
        "explanation": (
            "Gabarito: B (FGV). Não se separa sujeito ('Amigo') do verbo ('é'), nem a oração adjetiva restritiva ('que sabe tudo a seu respeito'). "
            "A locução intercalada 'mesmo assim' deve vir isolada entre vírgulas."
        ),
        "fgv_tip": "Regra de ouro da FGV em pontuação: nunca separe sujeito-verbo ou verbo-complemento por vírgula; isole expressões intercaladas.",
    },
    {
        "subject_slug": "lingua-portuguesa",
        "topic_tag": "Semântica e Figuras de Linguagem",
        "banca": "FGV",
        "orgao": "IBGE / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Agente / Analista",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Observe o fragmento: 'Se o átomo fosse do tamanho de uma bola de futebol e seu núcleo estivesse no Cristo Redentor, no Rio de Janeiro, "
            "os elétrons estariam em órbita em Salvador. Por isso somos formados por espaços vazios.'\n"
            "No intuito de explicar uma propriedade científica abstrata ao leitor, o autor apela primordialmente para:"
        ),
        "options": [
            {"key": "A", "text": "uma antítese, contrapondo termos de significados opostos para chocar o leitor."},
            {"key": "B", "text": "um eufemismo, suavizando uma realidade técnica de caráter agressivo."},
            {"key": "C", "text": "uma metonímia, substituindo o conceito real de espaço físico pelo nome de capitais brasileiras."},
            {"key": "D", "text": "uma comparação / analogia, projetando dimensões macroscópicas conhecidas para explicar uma escala microscópica invisível."},
            {"key": "E", "text": "uma prosopopeia, atribuindo sentimentos humanos a elementos da física quântica."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D (FGV). O autor usa uma analogia espacial macroscópica (distância Rio–Salvador vs bola de futebol) para tornar tangível a escala subatômica."
        ),
        "fgv_tip": "A FGV cobra figuras de linguagem associadas à intenção comunicativa e clareza argumentativa do texto.",
    },
    {
        "subject_slug": "controle-e-auditoria",
        "topic_tag": "Matriz de Planejamento e Achados",
        "banca": "FGV",
        "orgao": "TCE / CGU / SEFAZ (Prova Real FGV)",
        "year": 2024,
        "cargo": "Auditor de Controle",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "A Matriz de Planejamento de Auditoria orienta os trabalhos da equipe de auditoria governamental. "
            "Sobre os elementos da matriz de planejamento, assinale a afirmativa INCORRETA:"
        ),
        "options": [
            {"key": "A", "text": "Auxilia na delimitação do escopo e estabelece as questões de auditoria que balizarão os exames."},
            {"key": "B", "text": "Dados extraídos de sistemas como o SIAFI necessários para responder às questões configuram o campo 'informações requeridas'."},
            {"key": "C", "text": "Nela devem constar discriminadas de forma definitiva as evidências físicas e documentais coletadas que sustentam a opinião final no relatório."},
            {"key": "D", "text": "Os procedimentos e técnicas definidos na matriz representam as ações planejadas para obtenção das evidências."},
            {"key": "E", "text": "O objetivo geral delimita o propósito maior e o tema central da fiscalização."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (INCORRETA) (FGV). As evidências coletadas em campo pertencem à fase de EXECUÇÃO e são registradas na Matriz de Achados — não na Matriz de Planejamento."
        ),
        "fgv_tip": "Matriz de Planejamento (questões, informações requeridas, fontes, procedimentos) vs. Matriz de Achados (situação encontrada, critério, evidências, causa, efeito).",
    },
    {
        "subject_slug": "bancos-de-dados",
        "topic_tag": "Normalização (1FN, 2FN, 3FN) e SQL",
        "banca": "FGV",
        "orgao": "Tribunais / Senado (Prova Real FGV)",
        "year": 2023,
        "cargo": "Analista de TI",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Um analista normalizou uma tabela desnormalizada até a 3FN e elaborou consultas analíticas em SQL ANSI. "
            "Sobre normalização e SQL, assinale a opção correta:"
        ),
        "options": [
            {"key": "A", "text": "Para alcançar a 2FN a partir da 1FN, eliminam-se as dependências transitivas entre atributos não-chave."},
            {"key": "B", "text": "A cláusula GROUP BY define critérios de ordenação ascendente ou descendente dos registros."},
            {"key": "C", "text": "A normalização até a 3FN elimina totalmente redundâncias e dispensa operações de JOIN nas consultas."},
            {"key": "D", "text": "A instrução SQL que combina INNER JOIN com GROUP BY e funções de agregação (COUNT/SUM) permite agrupar registros relacionados para consolidar métricas."},
            {"key": "E", "text": "A 1FN permite grupos repetitivos e atributos multivalorados em uma mesma coluna."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D (FGV). INNER JOIN + GROUP BY + agregações consolida métricas entre tabelas normalizadas. "
            "A) Erro: dependências transitivas são removidas na 3FN (na 2FN removem-se dependências parciais). B) Erro: ordenação é ORDER BY. C) Erro: normalização exige mais JOINs. E) Erro: 1FN exige atomicidade."
        ),
        "fgv_tip": "1FN = valores atômicos; 2FN = sem dependência parcial; 3FN = sem dependência transitiva.",
    },
    {
        "subject_slug": "infraestrutura-ti",
        "topic_tag": "Linux e Permissões POSIX",
        "banca": "FGV",
        "orgao": "TJ / TRT / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Analista de Infraestrutura TI",
        "difficulty": "Fácil",
        "is_real": True,
        "statement": (
            "Ao executar 'ls -l transacao.log' em um servidor Linux, o terminal exibiu '-rwxr-xr--'. "
            "Na notação POSIX, o Proprietário, o Grupo e os Outros usuários possuem, respectivamente, os direitos de:"
        ),
        "options": [
            {"key": "A", "text": "leitura e escrita; apenas leitura; leitura e execução."},
            {"key": "B", "text": "apenas leitura; apenas escrita; apenas execução."},
            {"key": "C", "text": "apenas execução; leitura e escrita; leitura, escrita e execução."},
            {"key": "D", "text": "leitura e execução; leitura, escrita e execução; apenas escrita."},
            {"key": "E", "text": "leitura, escrita e execução; leitura e execução; apenas leitura."},
        ],
        "correct_key": "E",
        "explanation": (
            "Gabarito: E (FGV). '-' = arquivo regular; 'rwx' (7) = leitura, escrita e execução para o dono; "
            "'r-x' (5) = leitura e execução para o grupo; 'r--' (4) = apenas leitura para outros."
        ),
        "fgv_tip": "Permissões octais Linux na FGV: r=4, w=2, x=1 (rwxr-xr-- = 754).",
    },
    {
        "subject_slug": "infraestrutura-ti",
        "topic_tag": "Redes TCP/IP, VLAN e ARP",
        "banca": "FGV",
        "orgao": "TRT / MPE / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Analista de Redes",
        "difficulty": "Difícil",
        "is_real": True,
        "statement": (
            "Uma estação na VLAN 10 (10.10.10.0/24) não alcança um servidor na VLAN 20 (10.20.20.0/24), apesar do roteamento L3 ativo. "
            "Na tabela de roteamento da estação encontrou-se uma rota estática incorreta com máscara /8 (10.0.0.0/8). "
            "A causa da falha de acesso é:"
        ),
        "options": [
            {"key": "A", "text": "A rota padrão é sempre ignorada quando há divergência de VLAN."},
            {"key": "B", "text": "O switch L3 deveria encaminhar broadcast ARP entre VLANs diferentes por padrão."},
            {"key": "C", "text": "A máscara incorreta (/8) faz a estação considerar o servidor na mesma rede local, provocando tentativa indevida de resolução ARP na VLAN errada."},
            {"key": "D", "text": "O protocolo DNS responde apenas com o IP do gateway padrão."},
            {"key": "E", "text": "O handshake TCP exige que cliente e servidor estejam no mesmo domínio de broadcast."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (FGV). Com máscara /8, 10.20.20.x parece estar na mesma sub-rede de 10.10.10.x; "
            "a estação envia ARP broadcast local na VLAN 10 em vez de encaminhar o pacote ao gateway padrão."
        ),
        "fgv_tip": "ARP não atravessa roteadores/VLANs (domínios de broadcast distintos). Máscara errada faz o host tentar ARP local para IP remoto.",
    },
    {
        "subject_slug": "seguranca-informacao",
        "topic_tag": "Armazenamento, RAID e Backup",
        "banca": "FGV",
        "orgao": "MPE / TJ / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor / Analista de TI",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Um órgão planeja armazenamento crítico que garanta tolerância à falha simultânea de até dois discos rígidos sem perda de dados, "
            "mantendo o sistema em operação. Qual o nível de RAID mínimo exigido?"
        ),
        "options": [
            {"key": "A", "text": "RAID 0, por fazer espelhamento em blocos."},
            {"key": "B", "text": "RAID 1, por usar paridade distribuída avançada."},
            {"key": "C", "text": "RAID 5, por tolerar a falha de até dois discos simultaneamente."},
            {"key": "D", "text": "RAID 6, por utilizar dupla paridade distribuída em blocos, suportando a falha simultânea de até dois discos."},
            {"key": "E", "text": "RAID 10, que substitui integralmente a necessidade de rotinas de backup."},
        ],
        "correct_key": "D",
        "explanation": (
            "Gabarito: D (FGV). RAID 0 = sem redundância; RAID 1 = espelhamento (1 disco por par); RAID 5 = paridade simples (tolera 1 disco); "
            "RAID 6 = dupla paridade distribuída (tolera até 2 discos simultâneos). Nenhum RAID substitui backup contra ransomware/exclusão lógica."
        ),
        "fgv_tip": "RAID 5 tolera 1 falha; RAID 6 tolera 2 falhas simultâneas; RAID nunca substitui backup!",
    },
    {
        "subject_slug": "economia-sfn",
        "topic_tag": "Contabilidade Nacional (PIB Nominal vs Real)",
        "banca": "FGV",
        "orgao": "FGV (Prova Real - Adaptada)",
        "year": 2022,
        "cargo": "Economista / Analista",
        "difficulty": "Média",
        "is_real": True,
        "statement": (
            "Em uma economia com dois bens (X e Y): em 2020 (ano-base), produziu-se 1.000 un. de X a R$ 1,00 e 1.000 un. de Y a R$ 1,00. "
            "Em 2021, produziu-se 1.500 un. de X a R$ 2,00 e 600 un. de Y a R$ 3,00. "
            "As taxas de variação do PIB Nominal e do PIB Real entre 2020 e 2021 são, respectivamente:"
        ),
        "options": [
            {"key": "A", "text": "+50% e +25%."},
            {"key": "B", "text": "+100% e +80%."},
            {"key": "C", "text": "+140% e +5%."},
            {"key": "D", "text": "+120% e +10%."},
            {"key": "E", "text": "+100% e +5%."},
        ],
        "correct_key": "C",
        "explanation": (
            "Gabarito: C (+140% e +5%). PIB Nominal 2020 = 1000×1 + 1000×1 = 2.000. "
            "PIB Nominal 2021 = 1500×2 + 600×3 = 4.800 (variação = +2800/2000 = +140%). "
            "PIB Real 2021 (a preços de 2020) = 1500×1 + 600×1 = 2.100 (variação = +100/2000 = +5%)."
        ),
        "fgv_tip": "PIB Real sempre multiplica as quantidades do ano corrente pelos preços do ano-base.",
    },
]
