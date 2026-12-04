"""Daily monitor for BACEN 2026/2027 and similar >= R$ 15k public exams via Gemini Search + Telegram."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
import httpx

SCRIPT_DIR = Path(__file__).resolve().parent
ENV_PATH = SCRIPT_DIR / ".env"
STATE_PATH = SCRIPT_DIR / "monitor_state.json"

MONITOR_PROMPT = """Você é um monitor especializado em concursos públicos federais.
Verifique o andamento real e oficial (últimas 24h) do concurso do Banco Central do Brasil (Bacen) 2026/2027
(banca FGV, 100 vagas Auditor + 50 Técnico) e dos concursos similares com salários >= R$ 15 mil:
Receita Federal (RFB), CGU, TCU, Tesouro Nacional (STN), SEFAZ-BA, TCE-RJ, ANPD, SUSEP, CVM e BNDES.

Linha de base já conhecida (NÃO avise sobre isso):
- Bacen: Portaria MGI 5.508/2026, contrato FGV assinado em 18/11/2026, edital previsto até 30/12/2026, PLV 12/2026 aguardando sanção/veto.
- RFB: Portaria MGI 5.505, banca FGV definida, edital previsto dez/2026-jan/2027.
- CGU: edital Cebraspe publicado (inscrições encerradas nov/2026).

Priorize fontes oficiais (bcb.gov.br, conhecimento.fgv.br, in.gov.br, gov.br) e grandes portais (Gran, Direção, Folha Dirigida).
Busque APENAS novidades concretas: publicação de edital no DOU, cronograma, vagas/especialidades, retificações, ou sanção/veto presidencial.

REGRA DE SILÊNCIO:
Se NÃO houver novidade concreta além da linha de base (ou apenas artigos reciclados/especulativos), responda EXATAMENTE e APENAS:
SEM_NOVIDADES

Se houver novidade real, responda de forma clean, curta e direta em Telegram Markdown (sem excesso de emojis ou texto longo):
*[Órgão] — [O que mudou em 1 linha]* ([Data])

• [Ponto-chave 1]
• [Ponto-chave 2 (opcional)]

Fonte: [URL direta]
"""


def load_env(path: Path | None = None) -> dict[str, str]:
    """Load key=value pairs from .env file without overriding existing OS env vars."""
    target = path or ENV_PATH
    values: dict[str, str] = {}
    if target.exists():
        for raw in target.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            values[k.strip()] = v.strip().strip('"').strip("'")
    for key in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID", "GEMINI_API_KEY", "GEMINI_MODEL"):
        if key in os.environ and os.environ[key]:
            values[key] = os.environ[key]
    return values


def load_state(path: Path | None = None) -> dict:
    """Load last notification hash state."""
    target = path or STATE_PATH
    if not target.exists():
        return {"last_hash": "", "last_run": ""}
    try:
        return json.loads(target.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {"last_hash": "", "last_run": ""}


def save_state(state: dict, path: Path | None = None) -> None:
    """Persist monitor state to disk."""
    target = path or STATE_PATH
    target.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def query_gemini_with_search(api_key: str, model: str = "gemini-2.5-flash") -> str:
    """Call Gemini generateContent API with Google Search grounding enabled."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = {
        "contents": [{"parts": [{"text": MONITOR_PROMPT}]}],
        "tools": [{"google_search": {}}],
        "generationConfig": {"temperature": 0.2},
    }
    resp = httpx.post(url, params={"key": api_key}, json=payload, timeout=60.0)
    resp.raise_for_status()
    data = resp.json()
    parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    return "\n".join(p.get("text", "") for p in parts if p.get("text")).strip()


def send_telegram(bot_token: str, chat_id: str, text: str) -> None:
    """Send a Markdown message to a Telegram chat."""
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    resp = httpx.post(
        url,
        json={
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "Markdown",
            "disable_web_page_preview": False,
        },
        timeout=30.0,
    )
    resp.raise_for_status()


def run_monitor(test_mode: bool = False) -> str:
    """Run one monitoring cycle and notify Telegram only on concrete new updates."""
    env = load_env()
    bot_token = env.get("TELEGRAM_BOT_TOKEN", "")
    chat_id = env.get("TELEGRAM_CHAT_ID", "")
    api_key = env.get("GEMINI_API_KEY", "")
    model = env.get("GEMINI_MODEL", "gemini-2.5-flash")

    if not bot_token or not chat_id:
        raise RuntimeError("Configure TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID em scripts/.env")

    if test_mode:
        send_telegram(
            bot_token,
            chat_id,
            "✅ *Monitor BACEN & Similares ativo!*\nVocê será avisado aqui sempre que houver novidades oficiais.",
        )
        return "TEST_SENT"

    if not api_key:
        raise RuntimeError("Configure GEMINI_API_KEY em scripts/.env")

    result = query_gemini_with_search(api_key, model=model)
    now_iso = datetime.now(timezone.utc).isoformat()
    state = load_state()

    if not result or result.strip() == "SEM_NOVIDADES":
        state["last_run"] = now_iso
        save_state(state)
        return "SEM_NOVIDADES"

    msg_hash = hashlib.sha256(result.encode("utf-8")).hexdigest()
    if msg_hash == state.get("last_hash"):
        state["last_run"] = now_iso
        save_state(state)
        return "DUPLICATE_SKIPPED"

    send_telegram(bot_token, chat_id, result)
    save_state({"last_hash": msg_hash, "last_run": now_iso})
    return "NOTIFIED"


def main() -> None:
    parser = argparse.ArgumentParser(description="Monitor BACEN e concursos >= R$ 15k via Telegram")
    parser.add_argument("--test", action="store_true", help="Envia mensagem de teste para o Telegram")
    args = parser.parse_args()
    status = run_monitor(test_mode=args.test)
    print(f"[{datetime.now().isoformat(timespec='seconds')}] status={status}")


if __name__ == "__main__":
    main()
