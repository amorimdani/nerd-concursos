"""Curated, verified external articles and official docs mapped to edital topics/subtopics."""

from __future__ import annotations

import re
import unicodedata
from urllib.parse import quote_plus


def _norm(text: str) -> str:
    """Lowercase and strip diacritics for resilient keyword matching."""
    nfkd = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def _kw_match(kw: str, target: str) -> bool:
    """Match keyword on word boundaries to prevent substring false positives."""
    return re.search(r"(?<!\w)" + re.escape(kw.strip()) + r"(?!\w)", target) is not None


TI_SLUGS: frozenset[str] = frozenset({
    "tecnologia-informacao-geral",
    "engenharia-software",
    "seguranca-informacao",
    "bancos-de-dados",
    "infraestrutura-ti",
    "ciencia-de-dados",
    "gestao-governanca-ti",
})


def _link(title: str, url: str, source: str, kind: str = "artigo") -> dict[str, str]:
    return {"title": title, "url": url, "source": source, "kind": kind}


# Specific keyword rules: (keywords_tuple, subject_filter_or_None_or_frozenset, link_dict)
# Ordered from most specific to broadest so the best matching reference wins first.
KEYWORD_RULES: list[tuple[tuple[str, ...], str | frozenset[str] | None, dict[str, str]]] = [
    # --- LEGISLAÇÃO / PLANALTO (exata por número de lei/decreto) ---
    (("14.133", "14133", "nova lei de licitacoes", "licitacoes e contratos"), None,
     _link("Lei nº 14.133/2021 (Texto Oficial)", "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm", "Planalto", "lei")),
    (("14.133", "14133", "licitac"), "direito-administrativo",
     _link("Guia Nova Lei de Licitações", "https://www.gov.br/compras/pt-br/nllc", "Gov.br", "guia")),
    (("8.112", "8112", "regime juridico dos servidores", "pad", "processo administrativo disciplinar"), None,
     _link("Lei nº 8.112/1990 (Consolidada)", "https://www.planalto.gov.br/ccivil_03/leis/l8112cons.htm", "Planalto", "lei")),
    (("8.429", "8429", "improbidade"), None,
     _link("Lei nº 8.429/1992 (Improbidade)", "https://www.planalto.gov.br/ccivil_03/leis/l8429.htm", "Planalto", "lei")),
    (("14.230", "14230"), None,
     _link("Lei nº 14.230/2021 (Alteração LIA)", "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14230.htm", "Planalto", "lei")),
    (("12.846", "12846", "anticorrupcao"), None,
     _link("Lei nº 12.846/2013 (Anticorrupção)", "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12846.htm", "Planalto", "lei")),
    (("12.846", "anticorrupcao", "acordo de leniencia"), None,
     _link("Guia Lei Anticorrupção", "https://www.gov.br/cgu/pt-br/assuntos/integridade-privada/responsabilizacao-de-entes-privados/lei-anticorrupcao", "CGU", "guia")),
    (("12.527", "12527", "acesso a informacao", "lai"), None,
     _link("Lei nº 12.527/2011 (LAI)", "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm", "Planalto", "lei")),
    (("13.709", "13709", "lgpd", "protecao de dados pessoais", "dados pessoais"), None,
     _link("Lei nº 13.709/2018 (LGPD)", "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm", "Planalto", "lei")),
    (("9.784", "9784", "processo administrativo"), None,
     _link("Lei nº 9.784/1999 (Processo Adm.)", "https://www.planalto.gov.br/ccivil_03/leis/l9784.htm", "Planalto", "lei")),
    (("13.303", "13303", "estatais"), None,
     _link("Lei nº 13.303/2016 (Estatais)", "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/lei/l13303.htm", "Planalto", "lei")),
    (("12.813", "12813", "conflito de interesses"), None,
     _link("Lei nº 12.813/2013 (Conflito Interesses)", "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12813.htm", "Planalto", "lei")),
    (("1.171", "1171", "codigo de etica"), None,
     _link("Decreto nº 1.171/1994 (Ética)", "https://www.planalto.gov.br/ccivil_03/decreto/d1171.htm", "Planalto", "lei")),
    (("8.987", "8987", "concessao e permissao", "concessoes"), None,
     _link("Lei nº 8.987/1995 (Concessões)", "https://www.planalto.gov.br/ccivil_03/leis/l8987compilada.htm", "Planalto", "lei")),
    (("11.079", "11079", "parceria publico-privada", "ppp"), None,
     _link("Lei nº 11.079/2004 (PPPs)", "https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l11079compilado.htm", "Planalto", "lei")),
    (("11.107", "11107", "consorcios publicos"), None,
     _link("Lei nº 11.107/2005 (Consórcios)", "https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11107.htm", "Planalto", "lei")),
    (("13.019", "13019", "mrosc", "organizacoes da sociedade civil"), None,
     _link("Lei nº 13.019/2014 (MROSC)", "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l13019compilado.htm", "Planalto", "lei")),
    (("9.637", "9637", "organizacoes sociais"), None,
     _link("Lei nº 9.637/1998 (OS)", "https://www.planalto.gov.br/ccivil_03/leis/l9637.htm", "Planalto", "lei")),
    (("9.790", "9790", "oscip"), None,
     _link("Lei nº 9.790/1999 (OSCIP)", "https://www.planalto.gov.br/ccivil_03/leis/l9790.htm", "Planalto", "lei")),
    (("lc 179", "179/2021", "autonomia do banco central", "autonomia do bc"), None,
     _link("LC nº 179/2021 (Autonomia BC)", "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp179.htm", "Planalto", "lei")),
    (("lc 101", "101/2000", "lrf", "responsabilidade fiscal", "receita corrente liquida", "despesa com pessoal", "metas fiscais"), None,
     _link("LC nº 101/2000 (LRF)", "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm", "Planalto", "lei")),
    (("4.320", "4320", "empenho", "liquidacao", "pagamento", "creditos adicionais", "restos a pagar"), None,
     _link("Lei nº 4.320/1964 (Orçamento)", "https://www.planalto.gov.br/ccivil_03/leis/l4320.htm", "Planalto", "lei")),
    (("codigo de conduta da alta administracao", "alta administracao federal"), None,
     _link("Ética Pública — Presidência", "https://www.gov.br/planalto/pt-br/acesso-a-informacao/acoes-e-programas/governanca/etica-publica/sobre-a-cep/legislacao/lei-no-12-813-de-16-de-maio-de-2013-lei-de-conflito-de-interesses", "Gov.br", "guia")),

    # --- LÍNGUA PORTUGUESA ---
    (("coesao referencial",), "lingua-portuguesa",
     _link("Coesão Referencial", "https://www.todamateria.com.br/coesao-referencial/", "Toda Matéria", "artigo")),
    (("coesao sequencial",), "lingua-portuguesa",
     _link("Coesão Sequencial", "https://www.todamateria.com.br/coesao-sequencial/", "Toda Matéria", "artigo")),
    (("coesao", "coerencia", "elementos coesivos", "conectiv", "conectores"), "lingua-portuguesa",
     _link("Coesão e Coerência Textual", "https://www.todamateria.com.br/coesao-e-coerencia/", "Toda Matéria", "artigo")),
    (("crase",), "lingua-portuguesa",
     _link("Crase: regras e exemplos", "https://www.todamateria.com.br/crase/", "Toda Matéria", "artigo")),
    (("concordancia",), "lingua-portuguesa",
     _link("Concordância Verbal e Nominal", "https://www.todamateria.com.br/concordancia-verbal-e-nominal/", "Toda Matéria", "artigo")),
    (("regencia",), "lingua-portuguesa",
     _link("Regência Verbal", "https://www.todamateria.com.br/regencia-verbal/", "Toda Matéria", "artigo")),
    (("redacao oficial", "ortograf", "reescrita", "clareza"), "lingua-portuguesa",
     _link("Manual de Redação (Planalto)", "https://www4.planalto.gov.br/centrodeestudos/assuntos/manual-de-redacao-da-presidencia-da-republica", "Planalto", "guia")),

    # --- RACIOCÍNIO LÓGICO & ESTATÍSTICA ---
    (("tabela-verdade", "tabela verdade", "proposic", "conectiv", "equivalencia logica", "negacao", "tautologia", "contradicao"), "raciocinio-logico-estatistica",
     _link("Tabela-Verdade e Conectivos", "https://www.todamateria.com.br/tabela-verdade/", "Toda Matéria", "artigo")),
    (("logica proposicional", "argumentacao", "silogism", "deducao"), "raciocinio-logico-estatistica",
     _link("Tabela-Verdade para Concursos", "https://concursos.estrategia.com/portal/tabela-verdade-entenda/", "Estratégia", "artigo")),
    (("desvio-padrao", "desvio padrao", "variancia", "dispersao", "amplitude"), "raciocinio-logico-estatistica",
     _link("Desvio-Padrão e Dispersão", "https://brasilescola.uol.com.br/matematica/desvio-padrao.htm", "Brasil Escola", "artigo")),
    (("media", "mediana", "moda", "tendencia central"), "raciocinio-logico-estatistica",
     _link("Média, Moda e Mediana", "https://brasilescola.uol.com.br/matematica/moda-media-mediana.htm", "Brasil Escola", "artigo")),
    (("estatistica descritiva", "inferencial", "amostragem", "distribuicao", "histograma", "probabilidade", "regressao", "correlacao", "hipotese"), "raciocinio-logico-estatistica",
     _link("Estatística Descritiva", "https://concursos.estrategia.com/portal/estatistica-descritiva/", "Estratégia", "artigo")),

    # --- DIREITO CONSTITUCIONAL ---
    (("controle de constitucionalidade", "sumula vinculante", "reclamacao constitucional", "adi", "adc", "adpf", "inconstitucionalidade"), "direito-constitucional",
     _link("CF/88 — Controle Constitucional", "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm", "Planalto", "lei")),
    (("constituicao", "direitos", "garantias", "poder executivo", "poder legislativo", "poder judiciario", "ministerio publico", "ordem economica", "ordem social", "seguridade"), "direito-constitucional",
     _link("Constituição Federal de 1988", "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm", "Planalto", "lei")),

    # --- ECONOMIA & SFN (BANCO CENTRAL) ---
    (("pix", "pagamento instantaneo", "med "), None,
     _link("Pix — Banco Central", "https://www.bcb.gov.br/estabilidadefinanceira/pix", "BCB", "doc")),
    (("open finance", "sistema financeiro aberto"), None,
     _link("Open Finance — BCB", "https://www.bcb.gov.br/estabilidadefinanceira/openfinance", "BCB", "doc")),
    (("drex", "real digital", "cbdc"), None,
     _link("Drex (Real Digital) — BCB", "https://www.bcb.gov.br/estabilidadefinanceira/drex", "BCB", "doc")),
    (("spb", "sistema de pagamentos brasileiro", "str ", "arranjos de pagamento", "instituicoes de pagamento"), None,
     _link("SPB — Banco Central", "https://www.bcb.gov.br/estabilidadefinanceira/spb", "BCB", "doc")),
    (("basileia", "prudencial", "capital minimo", "basel"), None,
     _link("Recomendações de Basileia", "https://www.bcb.gov.br/estabilidadefinanceira/recomendacoesbasileia", "BCB", "doc")),
    (("copom", "selic", "politica monetaria", "metas de inflacao", "metas para a inflacao", "inflacao"), None,
     _link("Política Monetária e Copom", "https://www.bcb.gov.br/controleinflacao", "BCB", "doc")),
    (("sfn", "sistema financeiro nacional", "cmn", "cvm", "susep", "previc", "intermediacao financeira"), None,
     _link("Sistema Financeiro Nacional", "https://www.bcb.gov.br/estabilidadefinanceira/sfn", "BCB", "doc")),
    (("regulacao", "supervisao bancaria", "estabilidade financeira"), "economia-sfn",
     _link("Regulação do SFN — BCB", "https://www.bcb.gov.br/estabilidadefinanceira/regulacao", "BCB", "doc")),

    # --- CONTROLE E AUDITORIA ---
    (("controle interno", "tres linhas", "3 linhas", "auditoria interna", "cgu"), None,
     _link("Sistema de Controle Interno", "https://www.gov.br/cgu/pt-br/assuntos/auditoria-e-fiscalizacao/sistema-de-controle-interno", "CGU", "guia")),
    (("auditoria", "evidencia", "amostragem", "achado", "papéis de trabalho", "papeis de trabalho", "risco de auditoria", "normas de auditoria", "nbasp", "coso"), "controle-e-auditoria",
     _link("Manual de Auditoria (CGU)", "https://www.gov.br/cgu/pt-br/centrais-de-conteudo/publicacoes/auditoria-e-fiscalizacao/arquivos/manual-de-orientacoes-tecnicas.pdf", "CGU", "doc")),
    (("controle externo", "tcu", "tribunal de contas", "tomada de contas"), None,
     _link("Portal TCU — Controle Externo", "https://portal.tcu.gov.br/", "TCU", "doc")),

    # --- CASP & CONTABILIDADE PÚBLICA ---
    (("pcasp", "plano de contas"), None,
     _link("PCASP — Tesouro Nacional", "https://www.gov.br/tesouronacional/pt-br/contabilidade-e-custos/federacao/plano-de-contas-aplicado-ao-setor-publico-pcasp-1", "STN", "doc")),
    (("mcasp", "balanco orcamentario", "balanco financeiro", "balanco patrimonial", "dvc", "dfc", "dmpl", "variacoes patrimoniais", "receita publica", "despesa publica", "nbctsp", "patrimonio"), "casp",
     _link("MCASP — Tesouro Nacional", "https://www.gov.br/tesouronacional/pt-br/contabilidade-e-custos/manuais/manual-de-contabilidade-aplicada-ao-setor-publico-mcasp-1", "STN", "doc")),

    # --- ADMINISTRAÇÃO GERAL E PÚBLICA ---
    (("bsc", "balanced scorecard", "mapa estrategico", "indicadores estrategicos"), None,
     _link("Gestão com BSC (ENAP/EV.G)", "https://www.escolavirtual.gov.br/curso/103", "EV.G / ENAP", "curso")),
    (("planejamento estrategico", "gestao estrategica", "swot", "missao", "visao", "metas"), "administracao-geral-publica",
     _link("Guia Planejamento e BSC (ENAP)", "https://repositorio.enap.gov.br/handle/1/2410", "ENAP", "artigo")),

    # --- ENGENHARIA DE SOFTWARE & ARQUITETURA ---
    (("scrum", "sprint", "product owner", "scrum master", "backlog", "daily", "retrospectiva"), TI_SLUGS,
     _link("Scrum Guide Oficial (PT-BR)", "https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-PortugueseBR-3.0.pdf", "Scrum.org", "doc")),
    (("graphql", "schema", "mutation", "resolver"), TI_SLUGS,
     _link("GraphQL Learn (Oficial)", "https://graphql.org/learn/", "GraphQL.org", "doc")),
    (("microsservico", "microsservicos", "microservice", "microservices", "arquitetura de software", "monolit", "domain-driven", "ddd", "api gateway"), TI_SLUGS,
     _link("Microservices Guide", "https://martinfowler.com/articles/microservices.html", "Martin Fowler", "artigo")),
    (("12 factor", "twelve-factor", "twelve factor", "cloud native", "devops", "ci/cd", "entrega continua", "integracao continua"), TI_SLUGS,
     _link("The Twelve-Factor App (PT-BR)", "https://12factor.net/pt_br/", "12factor.net", "doc")),

    # --- SEGURANÇA DA INFORMAÇÃO ---
    (("owasp", "sql injection", "xss", "csrf", "vulnerabilidade", "vulnerabilidades", "seguranca em aplicacoes", "appsec", "injecao", "broken access"), TI_SLUGS,
     _link("OWASP Top 10 Oficial", "https://owasp.org/projects/top-ten", "OWASP", "doc")),
    (("api security", "seguranca de api"), TI_SLUGS,
     _link("OWASP API Security Top 10", "https://api-security.owasp.org/", "OWASP", "doc")),
    (("nist", "csf", "cybersecurity framework", "gestao de riscos ciberneticos", "resiliencia cibernetica"), TI_SLUGS,
     _link("NIST Cybersecurity Framework 2.0", "https://www.nist.gov/cyberframework", "NIST", "doc")),
    (("criptografia", "malware", "phishing", "ransomware", "firewall", "engenharia social", "autenticacao", "controle de acesso", "confidencialidade", "integridade", "disponibilidade", "backup"), "seguranca-informacao",
     _link("Cartilha de Segurança (CERT.br)", "https://cartilha.cert.br/", "CERT.br", "guia")),

    # --- BANCOS DE DADOS ---
    (("sql", "ddl", "dml", "dcl", "select", "join", "indice", "indices", "view", "views", "trigger", "procedure", "pl/pgsql", "transacao", "transacoes", "acid", "normalizacao", "sgbd", "postgresql", "relacional"), TI_SLUGS,
     _link("PostgreSQL SQL Tutorial", "https://www.postgresql.org/docs/current/tutorial-sql.html", "PostgreSQL", "doc")),

    # --- INFRAESTRUTURA DE TI ---
    (("kubernetes", "k8s", "pod", "pods", "deployment", "service", "ingress", "orquestracao"), TI_SLUGS,
     _link("Kubernetes Concepts (Oficial)", "https://kubernetes.io/docs/concepts/", "Kubernetes.io", "doc")),
    (("docker", "conteiner", "conteineres", "container", "containers", "dockerfile", "compose", "imagem"), TI_SLUGS,
     _link("Docker Docs — Containers", "https://docs.docker.com/learn/", "Docker Docs", "doc")),

    # --- CIÊNCIA DE DADOS & IA ---
    (("machine learning", "aprendizado de maquina", "supervisionado", "nao supervisionado", "classificacao", "regressao", "cluster", "clustering", "arvore de decisao", "random forest", "svm", "rede neural", "redes neurais", "overfitting", "validacao cruzada", "metrica", "metricas"), TI_SLUGS,
     _link("scikit-learn User Guide", "https://scikit-learn.org/stable/supervised_learning.html", "scikit-learn", "doc")),
]

# Fallback authoritative verified links per subject so 100% of subtopics have real links.
SUBJECT_FALLBACK_LINKS: dict[str, dict[str, str]] = {
    "lingua-portuguesa": _link("Manual de Redação (Planalto)", "https://www4.planalto.gov.br/centrodeestudos/assuntos/manual-de-redacao-da-presidencia-da-republica", "Planalto", "guia"),
    "raciocinio-logico-estatistica": _link("Estatística Básica (IBGE)", "https://educa.ibge.gov.br/", "IBGE", "doc"),
    "direito-constitucional": _link("Constituição Federal de 1988", "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm", "Planalto", "lei"),
    "direito-administrativo": _link("CF/88 — Administração Pública", "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm", "Planalto", "lei"),
    "prova-discursiva-atualidades": _link("Publicações do Banco Central", "https://www.bcb.gov.br/publicacoes", "BCB", "doc"),
    "economia-sfn": _link("Sistema Financeiro Nacional", "https://www.bcb.gov.br/estabilidadefinanceira/sfn", "BCB", "doc"),
    "controle-e-auditoria": _link("Sistema de Controle Interno", "https://www.gov.br/cgu/pt-br/assuntos/auditoria-e-fiscalizacao/sistema-de-controle-interno", "CGU", "guia"),
    "casp": _link("MCASP — Tesouro Nacional", "https://www.gov.br/tesouronacional/pt-br/contabilidade-e-custos/manuais/manual-de-contabilidade-aplicada-ao-setor-publico-mcasp-1", "STN", "doc"),
    "afo": _link("Lei de Responsabilidade Fiscal", "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm", "Planalto", "lei"),
    "administracao-geral-publica": _link("Repositório ENAP — Gestão Pública", "https://repositorio.enap.gov.br/handle/1/2410", "ENAP", "artigo"),
    "tecnologia-informacao-geral": _link("Governo Digital (Gov.br)", "https://www.gov.br/governodigital/pt-br", "Gov.br", "guia"),
    "engenharia-software": _link("Arquitetura de Software (Fowler)", "https://martinfowler.com/architecture/", "Martin Fowler", "artigo"),
    "seguranca-informacao": _link("Cartilha de Segurança (CERT.br)", "https://cartilha.cert.br/", "CERT.br", "guia"),
    "bancos-de-dados": _link("Documentação PostgreSQL", "https://www.postgresql.org/docs/current/tutorial.html", "PostgreSQL", "doc"),
    "infraestrutura-ti": _link("Kubernetes Concepts", "https://kubernetes.io/docs/concepts/", "Kubernetes.io", "doc"),
    "ciencia-de-dados": _link("scikit-learn User Guide", "https://scikit-learn.org/stable/user_guide.html", "scikit-learn", "doc"),
    "gestao-governanca-ti": _link("IN SGD/ME nº 94/2022 (TIC)", "https://www.gov.br/governodigital/pt-br/contratacoes-de-tic/instrucao-normativa-sgd-me-no-94-de-23-de-dezembro-de-2022", "Gov.br", "guia"),
}


def _build_search_link(subject_name: str, subtopic: str) -> dict[str, str]:
    """Generate a targeted article search link for a specific subtopic."""
    clean_sub = subtopic.strip().rstrip(".")
    # Keep query concise for better search relevance
    if len(clean_sub) > 100:
        clean_sub = clean_sub[:100].rsplit(" ", 1)[0]
    query = f"{clean_sub} {subject_name} artigo resumo".strip()
    return _link(
        "Buscar artigos sobre este subtópico",
        f"https://www.google.com/search?q={quote_plus(query)}",
        "Artigos",
        "busca",
    )


def get_links_for_item(
    subject_slug: str,
    subject_name: str,
    text: str,
    fallback_text: str = "",
) -> list[dict[str, str]]:
    """Return curated direct reference link(s) + a targeted search link for a topic/subtopic."""
    results: list[dict[str, str]] = []
    seen_urls: set[str] = set()

    norm_primary = _norm(text)
    norm_fallback = _norm(fallback_text)

    def _match(target: str) -> None:
        for keywords, slug_filter, link_obj in KEYWORD_RULES:
            if isinstance(slug_filter, str) and slug_filter != subject_slug:
                continue
            if isinstance(slug_filter, frozenset) and subject_slug not in slug_filter:
                continue
            if any(_kw_match(kw, target) for kw in keywords):
                if link_obj["url"] not in seen_urls:
                    results.append(link_obj)
                    seen_urls.add(link_obj["url"])
                if len(results) >= 2:
                    return

    _match(norm_primary)
    if not results and norm_fallback:
        _match(norm_fallback)

    if not results:
        fb = SUBJECT_FALLBACK_LINKS.get(subject_slug)
        if fb and fb["url"] not in seen_urls:
            results.append(fb)
            seen_urls.add(fb["url"])

    # Always include a targeted article search link specifically for this subtopic
    results.append(_build_search_link(subject_name, text))
    return results


def build_subtopic_links_map(
    subject_slug: str,
    subject_name: str,
    topic_title: str,
    subtopics: list[str],
) -> dict[str, list[dict[str, str]]]:
    """Build {subtopic_text: [link, ...]} for every subtopic of a topic."""
    return {
        sub: get_links_for_item(subject_slug, subject_name, sub, fallback_text=topic_title)
        for sub in subtopics
    }
