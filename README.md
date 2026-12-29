# BACEN Prep — Auditor (Área TI • Padrão FGV)

Plataforma integrada de estudos e simulação realista de prova para o concurso **Banco Central do Brasil (BACEN) — Auditor (Área TI / antigo Analista de TI)**, com foco na banca **FGV** (e suporte ao modo **Cebraspe**).

![BACEN Prep Preview](docs/preview.jpg)

---

## Principais Funcionalidades

### Simulado Realista de Prova
- **Presets oficiais em 1 clique:**
  - *Prova Padrão FGV (20q)* — 3 min/questão (60 min regressivo), corte de 60%.
  - *Maratona FGV (50q)* — 2h30 regressivo para resistência de prova.
  - *Estilo Cebraspe (20q)* — **1 errada anula 1 certa**, opção de deixar em branco sem penalidade e cálculo de pontuação líquida.
  - *Treino Rápido (10q)* — revisão diária mista.
  - *Caderno de Erros* — monta simulado exclusivamente com questões erradas recentemente.
- **Modo Prova (experiência de dia de exame):**
  - Cronômetro regressivo com barra de tempo e alertas visuais (âmbar < 20%, vermelho < 5%).
  - Alternância entre **Modo Prova (1 questão por vez)** e **Lista Corrida**.
  - **Cartão-Resposta lateral** com grade numerada (respondida, em branco, marcada para revisão, questão atual).
  - **Eliminação de alternativas (riscar)** via ícone de tesoura ou clique direito (`onContextMenu`).
  - **Atalhos de teclado:** `A`–`E` marcar alternativa, `←` / `→` navegar questões, `F` marcar para revisão.
  - Confirmação de entrega listando questões em branco e sinalizadas para revisão.
- **Pós-prova & Histórico clicável:**
  - Indicador **Aprovado no Corte / Abaixo do Corte**, pontuação líquida ou percentual, tempo médio por questão e desempenho por matéria.
  - Filtros de revisão comentada (*Todas*, *Erros*, *Em Branco*, *Acertos*) e atalho **"Refazer apenas os erros"**.
  - Clique em qualquer simulado no histórico para reabrir a revisão completa (`GET /api/simulados/{id}/result`).

### Navegação Integrada & Estudo Orientado
- **Visão Geral (Dashboard):** card **Próximo Passo Recomendado**, barra de progresso do edital, atalho para **Caderno de Erros**, desempenho por banca e **Desempenho por Matéria** com botão *"Reforçar"* na matéria mais fraca.
- **Sidebar inteligente:** progresso percentual do edital sempre visível e contador/atalho para o Caderno de Erros.
- **Matérias & Playlist:** botões diretos **"Treinar Questões"**, **"Simulado da Matéria"** e **"Praticar"** em cada tópico do edital.
- **Banco de Questões:** busca textual por enunciado/tema, filtros de status (*Todas*, *Não respondidas*, *Caderno de Erros*), origem (*Reais* vs *Inéditas*), banca, dificuldade, matéria/tópico/subtópico, limpeza rápida de filtros e eliminação de alternativas.
- **Guia Padrão FGV:** cards estratégicos com botão **"Treinar FGV nesta área"**.
- **Status do Concurso:** acompanhamento atualizado (**29/12/2026**) da janela de publicação do edital, linha do tempo oficial e radar de concursos similares (salários ≥ R$ 15 mil).

---

## Arquitetura

```text
nerd-concursos/
├── backend/
│   ├── app/
│   │   ├── main.py                # FastAPI entrypoint, migração SQLite idempotente e SPA estático
│   │   ├── models.py              # SQLAlchemy ORM (Subject, Topic, Question, SimuladoSession...)
│   │   ├── schemas.py             # Schemas Pydantic v2
│   │   ├── routers/
│   │   │   ├── dashboard.py       # Métricas, aproveitamento e contador do caderno de erros
│   │   │   ├── subjects.py        # Matérias, tópicos, busca e playlist pública
│   │   │   ├── questions.py       # Paginação, filtros por status/busca e gabarito comentado
│   │   │   └── simulados.py       # Criação, modos FGV/Cebraspe, correção e histórico
│   │   └── seed.py / seed_data.py # Carga inicial do edital e banco de questões
│   └── tests/                     # Testes automatizados (pytest + TestClient)
├── frontend/
│   └── src/
│       ├── App.tsx                # Navegação contextual entre views e sidebar
│       ├── api.ts / types.ts      # Cliente REST e contratos TypeScript
│       └── components/            # Dashboard, Subjects, Questions, Simulado, FGV e Status
├── scripts/                       # Monitoramento automático de editais (Google News RSS)
├── k8s/                           # Manifestos Kubernetes e CronJob de monitoramento
├── docs/preview.jpg               # Preview da interface
└── Dockerfile                     # Build multi-stage (React + FastAPI)
```

---

## Como Executar Localmente

### Backend (FastAPI)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend (React + Vite + Tailwind)
```bash
cd frontend
npm install
npm run dev
```

### Testes & Build
```bash
# Testes do backend
PYTHONPATH=backend pytest backend/tests -v

# Type-check + build de produção do frontend
cd frontend && npm run build
```

### Docker
```bash
docker build -t bacen-prep .
docker run -p 8000:8000 bacen-prep
```
Acesse `http://localhost:8000` (a API FastAPI serve automaticamente o build do frontend).

---

## Principais Endpoints da API

| Método | Rota | Descrição |
| --- | --- | --- |
| `GET` | `/api/health` | Healthcheck |
| `GET` | `/api/dashboard` | Progresso geral, aproveitamento, bancas, matérias e erros pendentes |
| `GET` | `/api/subjects` | Lista de matérias e progresso |
| `GET` | `/api/subjects/{slug}` | Detalhes da matéria, tópicos e playlist pública |
| `GET` | `/api/questions/paged` | Questões paginadas com filtros (`banca`, `subject_id`, `topic_id`, `status=wrong|unanswered`, `search`) |
| `POST` | `/api/questions/{id}/answer` | Avalia resposta e retorna comentário + dica FGV |
| `POST` | `/api/simulados` | Gera simulado (`exam_mode`: `fgv` \| `cebraspe` \| `custom`, `time_limit_seconds`, `only_wrong`) |
| `POST` | `/api/simulados/{id}/submit` | Corrige simulado, aplica regras da banca e grava tentativas |
| `GET` | `/api/simulados/{id}/result` | Reabre resultado e revisão comentada de simulado concluído |
