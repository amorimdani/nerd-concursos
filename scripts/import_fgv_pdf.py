"""Official FGV exam PDF + definitive gabarito importer for BACEN Auditor Prep."""

from __future__ import annotations

import argparse
import io
import os
import re
import sys
import unicodedata
from pathlib import Path
import httpx
from pypdf import PdfReader

BACKEND_DIR = Path(__file__).resolve().parents[1] / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DATABASE_URL", f"sqlite:///{BACKEND_DIR / 'bacen.db'}")

from app.database import Base, SessionLocal, engine  # noqa: E402
from app.models import Question, Subject  # noqa: E402


PRESETS = [
    {
        "name": "CGE-SC TI Manhã",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns102_-_auditor_do_estado_-_ciencias_da_computacao_manhacns102_tipo_1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cgesc2022_gabarito_definitivo_retificado_20230327.pdf",
        "gabarito_section": "Ciências da Computação - TIPO 1 (Manhã)",
        "orgao": "CGE-SC / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor do Estado - Ciências da Computação",
        "default_slug": "tecnologia-informacao-geral",
    },
    {
        "name": "CGE-SC TI Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns202_-_auditor_do_estado_-_ciencias_da_computacao_tardecns202_tipo_1_0.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cgesc2022_gabarito_definitivo_retificado_20230327.pdf",
        "gabarito_section": "Ciências da Computação - TIPO 1 (Tarde)",
        "orgao": "CGE-SC / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor do Estado - Ciências da Computação",
        "default_slug": "engenharia-software",
    },
    {
        "name": "CGE-SC Economia Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns205_-_auditor_do_estado_-_economia_tardecns205_tipo_1_0.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cgesc2022_gabarito_definitivo_retificado_20230327.pdf",
        "gabarito_section": "Economia - TIPO 1 (Tarde)",
        "orgao": "CGE-SC / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor do Estado - Economia",
        "default_slug": "economia-sfn",
    },
    {
        "name": "CGE-SC Contábeis Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns203_-_auditor_do_estado_-_ciencias_contabeis_tardecns203_tipo_1_0.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cgesc2022_gabarito_definitivo_retificado_20230327.pdf",
        "gabarito_section": "Ciências Contábeis - TIPO 1 (Tarde)",
        "orgao": "CGE-SC / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor do Estado - Ciências Contábeis",
        "default_slug": "casp",
    },
    {
        "name": "RFB Auditor-Fiscal Manhã",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns101-auditor-fiscal-da-receita-federal-do-brasil-afrfbcns101-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/serfb-gabarito-defintivo-auditor-_0.pdf",
        "gabarito_section": "TIPO 1 (Manhã)",
        "orgao": "Receita Federal / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor-Fiscal da Receita Federal",
        "default_slug": "direito-administrativo",
    },
    {
        "name": "RFB Auditor-Fiscal Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns201-auditor-fiscal-da-receita-federal-do-brasil-afrfbcns201-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/serfb-gabarito-defintivo-auditor-_0.pdf",
        "gabarito_section": "TIPO 1 (Tarde)",
        "orgao": "Receita Federal / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Auditor-Fiscal da Receita Federal",
        "default_slug": "economia-sfn",
    },
    {
        "name": "ALEMA Analista de Sistemas",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns105-tecnico-de-gestao-administrativa-analista-de-sistemascns105-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/alema-2023-gabarito-final-para-publicacao-retificado-04.10.2023.pdf",
        "gabarito_section": "Analista de Sistemas - TIPO 1",
        "orgao": "ALEMA / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Analista de Sistemas",
        "default_slug": "engenharia-software",
    },
    {
        "name": "ALEMA Suporte de Rede",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns106-tecnico-de-gestao-administrativa-analista-de-suporte-de-redecns106-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/alema-2023-gabarito-final-para-publicacao-retificado-04.10.2023.pdf",
        "gabarito_section": "Analista de Suporte de Rede - TIPO 1",
        "orgao": "ALEMA / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Analista de Suporte de Rede",
        "default_slug": "infraestrutura-ti",
    },
    {
        "name": "ALEMA Programador de Sistemas",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns133-tecnico-de-gestao-administrativa-programador-de-sistemascns133-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/alema-2023-gabarito-final-para-publicacao-retificado-04.10.2023.pdf",
        "gabarito_section": "Programador de Sistemas - TIPO 1",
        "orgao": "ALEMA / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Programador de Sistemas",
        "default_slug": "engenharia-software",
    },
    {
        "name": "ALEMA Desenvolvedor Web",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cnm201-assistente-legislativo-administrativo-criador-e-desenvolvedor-de-web-e-plataformas-digitaiscnm201tipo1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/alema-2023-gabarito-final-para-publicacao-retificado-04.10.2023.pdf",
        "gabarito_section": "Criador e Desenvolvedor de Web e Plataformas Digitais - TIPO 1",
        "orgao": "ALEMA / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Desenvolvedor Web e Plataformas Digitais",
        "default_slug": "tecnologia-informacao-geral",
    },
    {
        "name": "ALEMA Finanças Públicas / AFO",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns114-tecnico-de-gestao-administrativa-contador-financas-publicascns114-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/alema-2023-gabarito-final-para-publicacao-retificado-04.10.2023.pdf",
        "gabarito_section": "Contador - Finanças Públicas - TIPO 1",
        "orgao": "ALEMA / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Contador - Finanças Públicas",
        "default_slug": "afo",
    },
    {
        "name": "ALEMA Administrador",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns102-tecnico-de-gestao-administrativa-administradorcns102-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/alema-2023-gabarito-final-para-publicacao-retificado-04.10.2023.pdf",
        "gabarito_section": "Administrador - TIPO 1",
        "orgao": "ALEMA / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Administrador",
        "default_slug": "administracao-geral-publica",
    },
    {
        "name": "CGM-RJ Controle Interno",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/tecnico-de-controle-internocgm-tci-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/edital-cgm-gabarito-definitivo.pdf",
        "gabarito_section": "Técnico de Controle Interno - TIPO 1",
        "orgao": "CGM-RJ / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Técnico de Controle Interno",
        "default_slug": "controle-e-auditoria",
    },
    {
        "name": "SEFAZ-AM Analista TI Manhã",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/analista_de_tecnologia_da_informacao_da_fazenda_estadual_manhacns003_tipo_1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/sefazam2022_gabarito_definitivo.pdf",
        "gabarito_section": "Analista de Tecnologia da Informação da Fazenda Estadual – Prova 1 – Tipo 1",
        "orgao": "SEFAZ-AM / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Analista de Tecnologia da Informação",
        "default_slug": "tecnologia-informacao-geral",
    },
    {
        "name": "SEFAZ-AM Analista TI Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/analista_de_tecnologia_da_informacao_da_fazenda_estadual_tardecns203_tipo_1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/sefazam2022_gabarito_definitivo.pdf",
        "gabarito_section": "Analista de Tecnologia da Informação da Fazenda Estadual – Prova 2 – Tipo 1",
        "orgao": "SEFAZ-AM / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Analista de Tecnologia da Informação",
        "default_slug": "engenharia-software",
    },
    {
        "name": "SEFAZ-AM Auditor Finanças Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/auditor_de_financas_e_controle_do_tesouro_estadual_tardecns202_tipo_1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/sefazam2022_gabarito_definitivo.pdf",
        "gabarito_section": "Auditor de Finanças e Controle do Tesouro Estadual – Prova 2 – Tipo 1",
        "orgao": "SEFAZ-AM / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Auditor de Finanças e Controle",
        "default_slug": "afo",
    },
    {
        "name": "TCE-PE Analista TI",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/analista-de-controle-externo-tecnologia-da-informacaocns103-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito_definitivo_tce-pe_retificado-17.07.2026.pdf",
        "gabarito_section": "Analista de Controle Externo - Tecnologia da Informação - 1 -",
        "orgao": "TCE-PE / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Analista de Controle Externo - TI",
        "default_slug": "engenharia-software",
    },
    {
        "name": "TCE-PE Auditor TI",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/auditor-de-controle-externo-tecnologia-da-informacaocns203-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito_definitivo_tce-pe_retificado-17.07.2026.pdf",
        "gabarito_section": "Auditor de Controle Externo - Tecnologia da Informação - 1 -",
        "orgao": "TCE-PE / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Auditor de Controle Externo - TI",
        "default_slug": "engenharia-software",
    },
    {
        "name": "TCE-PE Auditor Contas Públicas",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/auditor-de-controle-externo-contas-publicas-cns201-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito_definitivo_tce-pe_retificado-17.07.2026.pdf",
        "gabarito_section": "Auditor de Controle Externo - Contas Públicas - 1 -",
        "orgao": "TCE-PE / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Auditor de Controle Externo - Contas Públicas",
        "default_slug": "controle-e-auditoria",
    },
    {
        "name": "ALEMA Direito Constitucional",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns101-consultor-legislativo-especial-direito-constitucionalcns101-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/alema-2023-gabarito-final-para-publicacao-retificado-04.10.2023.pdf",
        "gabarito_section": "Consultor Legislativo Especial - Direito Constitucional - TIPO 1",
        "orgao": "ALEMA / FGV (Prova Real)",
        "year": 2023,
        "cargo": "Consultor Legislativo - Direito Constitucional",
        "default_slug": "direito-constitucional",
    },
    {
        "name": "SEFAZ-AM Auditor Finanças Manhã",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/auditor_de_financas_e_controle_do_tesouro_estadual_manhacns002_tipo_1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/sefazam2022_gabarito_definitivo.pdf",
        "gabarito_section": "Auditor de Finanças e Controle do Tesouro Estadual – Prova 1 – Tipo 1",
        "orgao": "SEFAZ-AM / FGV (Prova Real)",
        "year": 2022,
        "cargo": "Auditor de Finanças e Controle",
        "default_slug": "raciocinio-logico-estatistica",
    },
    {
        "name": "SEPLAG-RJ Planejamento e Orçamento Manhã",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns05-analista-de-planejamento-e-orcamento-planejamento-e-orcamento-cns05-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/seplag-rj-2026-gabaritos-para-publicacao_0.pdf",
        "gabarito_section": "Planejamento e Orçamento - PROVA 1 - Manhã",
        "orgao": "SEPLAG-RJ / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Analista de Planejamento e Orçamento",
        "default_slug": "afo",
    },
    {
        "name": "SEPLAG-RJ Planejamento e Orçamento Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns06-analista-de-planejamento-e-orcamento-planejamento-e-orcamento-cns06-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/seplag-rj-2026-gabaritos-para-publicacao_0.pdf",
        "gabarito_section": "Planejamento e Orçamento - PROVA 1 - Tarde",
        "orgao": "SEPLAG-RJ / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Analista de Planejamento e Orçamento",
        "default_slug": "afo",
    },
    {
        "name": "SEPLAG-RJ APO TI Manhã",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns07-analista-de-planejamento-e-orcamento-tecnologia-da-informacao-cns07-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/seplag-rj-2026-gabaritos-para-publicacao_0.pdf",
        "gabarito_section": "Tecnologia da Informação - PROVA 1 - Manhã",
        "orgao": "SEPLAG-RJ / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Analista de Planejamento e Orçamento - TI",
        "default_slug": "tecnologia-informacao-geral",
    },
    {
        "name": "SEPLAG-RJ APO TI Tarde",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns08-analista-de-planejamento-e-orcamento-tecnologia-da-informacao-cns08-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/seplag-rj-2026-gabaritos-para-publicacao_0.pdf",
        "gabarito_section": "Tecnologia da Informação - PROVA 1 - Tarde",
        "orgao": "SEPLAG-RJ / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Analista de Planejamento e Orçamento - TI",
        "default_slug": "gestao-governanca-ti",
    },
    {
        "name": "TCE-SC 2026 Auditor TI",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns003-auditor-fiscal-de-controle-externo-ciencias-da-computacao-sistemas-de-informacao-engenharia-de-computacao-e-engenharia-de-software-cns003-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito-definitivo-tce-sc_0.pdf",
        "gabarito_section": "Computação e Engenharia de Software - 1",
        "orgao": "TCE-SC / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Auditor Fiscal de Controle Externo - TI",
        "default_slug": "tecnologia-informacao-geral",
    },
    {
        "name": "TCE-SC 2026 Auditor Direito",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/cns004-auditor-fiscal-de-controle-externo-direito-cns004-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito-definitivo-tce-sc_0.pdf",
        "gabarito_section": "Auditor Fiscal de Controle Externo - Direito - 1",
        "orgao": "TCE-SC / FGV (Prova Real)",
        "year": 2026,
        "cargo": "Auditor Fiscal de Controle Externo - Direito",
        "default_slug": "direito-constitucional",
    },
    {
        "name": "TCE-RR 2025 Banco de Dados",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/analista-administrativo-tecnologia-com-especialidade-em-banco-de-dadoscns402-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito_definitivo_tcerr_auditor-e-analista_ap01.pdf",
        "gabarito_section": "Banco de Dados - TIPO 1",
        "orgao": "TCE-RR / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Analista TI - Banco de Dados",
        "default_slug": "bancos-de-dados",
    },
    {
        "name": "TCE-RR 2025 Análise de Dados",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/auditor-de-controle-externo-tecnologia-com-especialidade-em-analise-de-dadoscns306-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito_definitivo_tcerr_10.03.2025.pdf",
        "gabarito_section": "Análise de Dados - TIPO 1",
        "orgao": "TCE-RR / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Auditor TI - Análise de Dados",
        "default_slug": "ciencia-de-dados",
    },
    {
        "name": "TCE-RR 2025 Desenvolvimento de Sistemas",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/analista-administrativo-tecnologia-com-especialidade-em-desenvolvimento-de-sistemascns401-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito_definitivo_tcerr_auditor-e-analista_ap01.pdf",
        "gabarito_section": "Desenvolvimento de Sistemas - TIPO 1",
        "orgao": "TCE-RR / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Analista TI - Desenvolvimento de Sistemas",
        "default_slug": "engenharia-software",
    },
    {
        "name": "TRT-24 2025 Analista TI",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/area-apoio-especializado-tecnologia-da-informacaocns110-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabaritodefinitivo_trt24-analista.pdf",
        "gabarito_section": "Área Apoio Especializado - Tecnologia da Informação - 1",
        "orgao": "TRT-24 / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Analista Judiciário - TI",
        "default_slug": "gestao-governanca-ti",
    },
    {
        "name": "TRT-24 2025 Técnico TI",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/tecnico-judiciario-apoio-especializado-tecnologia-da-informacaocns202-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabarito_definitivo_trt2024_v3.pdf",
        "gabarito_section": "Técnico Judiciário - Área Apoio Especializado - Tecnologia da Informação - TIPO 1",
        "orgao": "TRT-24 / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Técnico Judiciário - TI",
        "default_slug": "infraestrutura-ti",
    },
    {
        "name": "TRT-24 2025 Estatística",
        "prova_url": "https://conhecimento.fgv.br/sites/default/files/concursos/area-apoio-especializado-estatisticacns106-tipo-1.pdf",
        "gabarito_url": "https://conhecimento.fgv.br/sites/default/files/concursos/gabaritodefinitivo_trt24-analista.pdf",
        "gabarito_section": "Área Apoio Especializado - Estatística - 1",
        "orgao": "TRT-24 / FGV (Prova Real)",
        "year": 2025,
        "cargo": "Analista Judiciário - Estatística",
        "default_slug": "raciocinio-logico-estatistica",
    },
]


def _norm(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text.lower().replace("–", "-").replace("—", "-"))
    collapsed = "".join(c for c in nfkd if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", collapsed).strip()


def parse_gabarito_pdf(pdf_bytes: bytes, section_filter: str) -> dict[int, str]:
    """Extract {question_number: 'A'..'E'} from an FGV definitive gabarito PDF."""
    reader = PdfReader(io.BytesIO(pdf_bytes))
    full_text = "\n".join(page.extract_text() or "" for page in reader.pages)
    lines = [ln.strip() for ln in full_text.splitlines() if ln.strip()]

    target_norm = _norm(section_filter)
    active = False
    pending_nums: list[int] = []
    answers: dict[int, str] = {}

    for line in lines:
        ln_norm = _norm(line)
        if target_norm in ln_norm:
            active = True
            pending_nums = []
            continue
        if active and (
            any(m in ln_norm for m in ("tipo 1", "tipo 2", "tipo 3", "tipo 4", "- 2 -", "- 3 -", "- 4 -", "prova 2", "prova 3", "prova 4"))
            or ln_norm.startswith(("analista ", "auditor "))
            or ln_norm.endswith(" - 2")
        ):
            if target_norm not in ln_norm and answers:
                break
        if not active:
            continue

        tokens = line.split()
        if tokens and all(t.isdigit() for t in tokens):
            pending_nums = [int(t) for t in tokens]
        elif pending_nums and len(tokens) == len(pending_nums) and all(t in {"A", "B", "C", "D", "E", "*", "X"} for t in tokens):
            for num, ans in zip(pending_nums, tokens):
                if ans in {"A", "B", "C", "D", "E"}:
                    answers[num] = ans
            pending_nums = []

    return answers


_SECTION_HINTS = [
    ("lingua portuguesa", "lingua-portuguesa"),
    ("raciocinio logico", "raciocinio-logico-estatistica"),
    ("estatistica", "raciocinio-logico-estatistica"),
    ("matematica", "raciocinio-logico-estatistica"),
    ("direito constitucional", "direito-constitucional"),
    ("direito administrativo", "direito-administrativo"),
    ("administracao publica", "administracao-geral-publica"),
    ("administracao geral", "administracao-geral-publica"),
    ("administracao financeira e orcamentaria", "afo"),
    ("contabilidade publica", "casp"),
    ("contabilidade aplicada ao setor publico", "casp"),
    ("contabilidade geral", "casp"),
    ("auditoria", "controle-e-auditoria"),
    ("controle", "controle-e-auditoria"),
    ("economia", "economia-sfn"),
    ("financas publicas", "economia-sfn"),
    ("banco de dados", "bancos-de-dados"),
    ("bancos de dados", "bancos-de-dados"),
    ("engenharia de software", "engenharia-software"),
    ("seguranca da informacao", "seguranca-informacao"),
    ("ciencia de dados", "ciencia-de-dados"),
    ("governanca de ti", "gestao-governanca-ti"),
    ("redes", "infraestrutura-ti"),
]


def _has_word(text_norm: str, phrase: str) -> bool:
    return bool(re.search(rf"\b{re.escape(phrase)}\b", text_norm))


def classify_subject_slug(section_name: str, statement: str, default_slug: str) -> str:
    """Map an FGV exam section header or question text to a BACEN subject slug."""
    sec_norm = _norm(section_name)
    ti_defaults = {
        "tecnologia-informacao-geral",
        "ciencia-de-dados",
        "engenharia-software",
        "seguranca-informacao",
        "infraestrutura-ti",
        "bancos-de-dados",
        "gestao-governanca-ti",
    }
    for hint, slug in _SECTION_HINTS:
        if _has_word(sec_norm, hint):
            if slug == "controle-e-auditoria" and default_slug in ti_defaults and "controle externo" in sec_norm:
                break
            return slug

    stmt_norm = _norm(statement)
    if any(_has_word(stmt_norm, k) for k in ("sql", "select", "tabela relacional", "normalizacao", "3fn", "sgbd", "chave primaria", "chave estrangeira", "join", "group by")):
        return "bancos-de-dados"
    if any(_has_word(stmt_norm, k) for k in ("scrum", "uml", "devops", "ci/cd", "requisitos", "padrao de projeto", "orientacao a objetos", "polimorfismo", "heranca", "api rest", "html", "css", "javascript", "python", "java", "teste de software", "kanban", "git", "algoritmo", "estrutura de dados", "classe", "objeto", "json", "xml", "microservices", "microsservicos")):
        return "engenharia-software"
    if any(_has_word(stmt_norm, k) for k in ("criptografia", "iso 27001", "lgpd", "tls", "firewall", "assinatura digital", "owasp", "xss", "sql injection", "ransomware", "malware", "certificado digital")):
        return "seguranca-informacao"
    if any(_has_word(stmt_norm, k) for k in ("linux", "tcp/ip", "dns", "vlan", "nuvem", "kubernetes", "docker", "switch", "roteador", "dhcp", "raid", "http", "osi", "ipv4", "ipv6", "vpn")):
        return "infraestrutura-ti"
    if any(_has_word(stmt_norm, k) for k in ("cobit", "itil", "governanca de ti", "pmbok", "gerenciamento de servicos")):
        return "gestao-governanca-ti"
    if any(_has_word(stmt_norm, k) for k in ("machine learning", "deep learning", "regressao", "cluster", "data warehouse", "olap", "oltp", "big data", "inteligencia artificial")):
        return "ciencia-de-dados"
    if any(_has_word(stmt_norm, k) for k in ("ppa", "ldo", "loa", "credito adicional", "lrf", "empenho", "liquidacao")):
        return "afo"
    if any(_has_word(stmt_norm, k) for k in ("balanco orcamentario", "restos a pagar", "mcasp", "variacao patrimonial")):
        return "casp"
    if any(_has_word(stmt_norm, k) for k in ("selic", "bacen", "inflacao", "is-lm", "pib", "politica monetaria")):
        return "economia-sfn"
    return default_slug


def _clean_page_lines(page_text: str) -> list[str]:
    """Remove FGV page headers/footers and return clean lines."""
    out: list[str] = []
    for raw in page_text.splitlines():
        line = raw.strip()
        if not line:
            continue
        low = _norm(line)
        if "tipo branca" in low or "tipo verde" in low or "tipo amarela" in low or "tipo azul" in low:
            continue
        if low.startswith("controladoria geral") or low.startswith("receita federal") or low.startswith("fgv"):
            if "página" in low or len(line) < 65:
                continue
        if re.match(r"^pagina\s+\d+", low):
            continue
        out.append(line)
    return out


def parse_prova_pdf(pdf_bytes: bytes) -> list[dict]:
    """Parse numbered questions and (A)-(E) options from an FGV exam PDF."""
    reader = PdfReader(io.BytesIO(pdf_bytes))
    all_lines: list[str] = []
    for page in reader.pages:
        txt = page.extract_text() or ""
        if len(txt.strip()) < 80:
            continue
        all_lines.extend(_clean_page_lines(txt))

    questions: list[dict] = []
    current_section = ""
    current_q: dict | None = None
    current_opt_key: str | None = None

    def _flush():
        nonlocal current_q, current_opt_key
        if current_q and len(current_q["options"]) == 5 and len(current_q["statement"].strip()) >= 20:
            questions.append(current_q)
        current_q = None
        current_opt_key = None

    for line in all_lines:
        ln_norm = _norm(line)
        if len(line) <= 60 and any(k in ln_norm for k in ("conhecimentos especificos", "conhecimentos tecnicos", "modulo ii")):
            current_section = ""
        elif (
            len(line) <= 55
            and line[0].isupper()
            and not line.endswith(".")
            and "," not in line
            and any(_has_word(ln_norm, hint) for hint, _ in _SECTION_HINTS)
        ):
            current_section = line

        m_qnum = re.match(r"^(\d{1,3})$", line)
        if m_qnum:
            num = int(m_qnum.group(1))
            if 1 <= num <= 120:
                _flush()
                current_q = {
                    "number": num,
                    "section": current_section,
                    "statement": "",
                    "options": [],
                }
                continue

        if not current_q:
            continue

        m_opt = re.match(r"^\(([A-E])\)\s*(.+)$", line)
        if m_opt:
            key, text = m_opt.group(1), m_opt.group(2).strip()
            current_opt_key = key
            current_q["options"].append({"key": key, "text": text})
            continue

        if current_opt_key and current_q["options"]:
            current_q["options"][-1]["text"] += " " + line
        else:
            sep = "\n" if current_q["statement"] else ""
            current_q["statement"] += sep + line

    _flush()
    return questions


def import_exam_from_bytes(
    prova_bytes: bytes,
    gabarito_bytes: bytes,
    gabarito_section: str,
    orgao: str,
    year: int,
    cargo: str,
    default_slug: str,
    dry_run: bool = False,
) -> dict[str, int]:
    """Parse exam + gabarito PDFs and insert real FGV questions into database."""
    gabarito = parse_gabarito_pdf(gabarito_bytes, gabarito_section)
    parsed_qs = parse_prova_pdf(prova_bytes)

    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    inserted = 0
    skipped = 0
    try:
        subjects = {s.slug: s for s in db.query(Subject).all()}
        existing_stmts = {row[0] for row in db.query(Question.statement).all()}

        for pq in parsed_qs:
            correct_key = gabarito.get(pq["number"])
            if not correct_key:
                skipped += 1
                continue
            stmt = pq["statement"].strip()
            if stmt in existing_stmts:
                skipped += 1
                continue
            slug = classify_subject_slug(pq["section"], stmt, default_slug)
            subj = subjects.get(slug) or subjects.get(default_slug)
            if not subj:
                skipped += 1
                continue

            if not dry_run:
                db.add(
                    Question(
                        subject_id=subj.id,
                        topic_tag=pq["section"][:190] if pq["section"] else cargo[:190],
                        banca="FGV",
                        orgao=orgao,
                        year=year,
                        cargo=cargo,
                        difficulty="Média",
                        is_real=True,
                        statement=stmt,
                        options=pq["options"],
                        correct_key=correct_key,
                        explanation=(
                            f"Gabarito oficial definitivo FGV: alternativa {correct_key}. "
                            f"(Questão #{pq['number']} — {orgao}, {year}, cargo {cargo})."
                        ),
                        fgv_tip="Questão oficial extraída diretamente de caderno de prova + gabarito definitivo da FGV.",
                    )
                )
            existing_stmts.add(stmt)
            inserted += 1

        if not dry_run:
            db.commit()
    finally:
        db.close()

    return {"parsed": len(parsed_qs), "gabarito": len(gabarito), "inserted": inserted, "skipped": skipped}


def run_presets(limit: int | None = None, dry_run: bool = False) -> None:
    """Download and import official FGV exam presets."""
    items = PRESETS[:limit] if limit else PRESETS
    total_inserted = 0
    gab_cache: dict[str, bytes] = {}

    for item in items:
        print(f"Downloading {item['name']}...")
        r_prv = httpx.get(item["prova_url"], follow_redirects=True, timeout=60.0)
        r_prv.raise_for_status()

        gab_url = item["gabarito_url"]
        if gab_url not in gab_cache:
            r_gab = httpx.get(gab_url, follow_redirects=True, timeout=60.0)
            r_gab.raise_for_status()
            gab_cache[gab_url] = r_gab.content

        stats = import_exam_from_bytes(
            prova_bytes=r_prv.content,
            gabarito_bytes=gab_cache[gab_url],
            gabarito_section=item["gabarito_section"],
            orgao=item["orgao"],
            year=item["year"],
            cargo=item["cargo"],
            default_slug=item["default_slug"],
            dry_run=dry_run,
        )
        total_inserted += stats["inserted"]
        print(f"  -> {item['name']}: {stats}")

    print(f"Total inserted: {total_inserted}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Importa questões reais de PDFs oficiais da FGV")
    parser.add_argument("--limit", type=int, default=None, help="Limita quantidade de provas preset")
    parser.add_argument("--dry-run", action="store_true", help="Simula sem gravar no banco")
    args = parser.parse_args()
    run_presets(limit=args.limit, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
