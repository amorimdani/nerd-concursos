"""Daily monitor for BACEN 2026/2027 and similar >= R$ 15k public exams via Google News RSS + Telegram."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote_plus
import httpx

SCRIPT_DIR = Path(__file__).resolve().parent
ENV_PATH = SCRIPT_DIR / ".env"
STATE_PATH = Path(os.environ.get("MONITOR_STATE_PATH", str(SCRIPT_DIR / "monitor_state.json")))

RSS_QUERY = (
    'concurso ("Banco Central" OR BACEN OR "Receita Federal" OR CGU OR TCU '
    'OR "Tesouro Nacional" OR "SEFAZ-BA" OR "TCE-RJ" OR ANPD OR SUSEP OR CVM OR BNDES) '
    '(edital OR banca OR FGV OR vagas OR cronograma OR retificacao) when:2d'
)
GOOGLE_NEWS_RSS_URL = (
    f"https://news.google.com/rss/search?q={quote_plus(RSS_QUERY)}&hl=pt-BR&gl=BR&ceid=BR:pt-419"
)
MAX_ITEMS_PER_RUN = 5
MAX_SEEN_LINKS = 200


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


def _escape_md(text: str) -> str:
    """Escape characters that break legacy Telegram Markdown."""
    return re.sub(r"([*_`\[])", r"\\\1", text)


def query_google_news_rss(url: str = GOOGLE_NEWS_RSS_URL) -> list[dict[str, str]]:
    """Fetch and parse recent exam news items from Google News RSS."""
    resp = httpx.get(url, timeout=30.0, follow_redirects=True)
    resp.raise_for_status()
    root = ET.fromstring(resp.text)
    items: list[dict[str, str]] = []
    for item in root.findall("./channel/item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_date = (item.findtext("pubDate") or "").strip()
        if title and link:
            items.append({"title": title, "link": link, "pub_date": pub_date})
    return items


def format_news_message(items: list[dict[str, str]]) -> str:
    """Format RSS items into a clean Telegram Markdown message."""
    lines = ["🚨 *Monitor Concursos (Google News)*", ""]
    for item in items[:MAX_ITEMS_PER_RUN]:
        title = _escape_md(item["title"])
        lines.append(f"• {title}")
        lines.append(f"  {item['link']}")
    return "\n".join(lines)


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
    """Run one monitoring cycle via Google News RSS and notify Telegram on new items."""
    env = load_env()
    bot_token = env.get("TELEGRAM_BOT_TOKEN", "")
    chat_id = env.get("TELEGRAM_CHAT_ID", "")

    if not bot_token or not chat_id:
        raise RuntimeError("Configure TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID em scripts/.env")

    if test_mode:
        send_telegram(
            bot_token,
            chat_id,
            "✅ *Monitor BACEN & Similares ativo!*\nVocê será avisado aqui sempre que houver novidades no Google News.",
        )
        return "TEST_SENT"

    items = query_google_news_rss()
    now_iso = datetime.now(timezone.utc).isoformat()
    state = load_state()
    seen_links = list(state.get("seen_links", []))
    seen_set = set(seen_links)

    new_items = [item for item in items if item["link"] not in seen_set]
    if not new_items:
        state["last_run"] = now_iso
        save_state(state)
        return "SEM_NOVIDADES"

    message = format_news_message(new_items)
    msg_hash = hashlib.sha256(message.encode("utf-8")).hexdigest()
    if msg_hash == state.get("last_hash"):
        state["last_run"] = now_iso
        save_state(state)
        return "DUPLICATE_SKIPPED"

    send_telegram(bot_token, chat_id, message)
    updated_links = (seen_links + [i["link"] for i in new_items[:MAX_ITEMS_PER_RUN]])[-MAX_SEEN_LINKS:]
    save_state({"last_hash": msg_hash, "last_run": now_iso, "seen_links": updated_links})
    return "NOTIFIED"


def main() -> None:
    parser = argparse.ArgumentParser(description="Monitor BACEN e concursos >= R$ 15k via Telegram")
    parser.add_argument("--test", action="store_true", help="Envia mensagem de teste para o Telegram")
    args = parser.parse_args()
    status = run_monitor(test_mode=args.test)
    print(f"[{datetime.now().isoformat(timespec='seconds')}] status={status}")


if __name__ == "__main__":
    main()
