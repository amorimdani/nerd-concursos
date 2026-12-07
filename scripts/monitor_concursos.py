"""Daily monitor for BACEN 2026/2027 and similar >= R$ 15k public exams via Google News RSS + Telegram."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote_plus
import httpx

SCRIPT_DIR = Path(__file__).resolve().parent
ENV_PATH = SCRIPT_DIR / ".env"
STATE_PATH = Path(os.environ.get("MONITOR_STATE_PATH", str(SCRIPT_DIR / "monitor_state.json")))

RSS_QUERY = (
    'concurso ("Banco Central" OR BACEN OR "Receita Federal" OR TCU OR CGU '
    'OR "Câmara dos Deputados" OR Senado OR "Auditor Fiscal" OR Magistratura '
    'OR "Ministério Público" OR Procurador OR "20 mil" OR "R$ 20" OR "25 mil" OR "30 mil") '
    '(edital OR banca OR vagas OR cronograma OR autorizado OR inscrições) when:2d'
)
GOOGLE_NEWS_RSS_URL = (
    f"https://news.google.com/rss/search?q={quote_plus(RSS_QUERY)}&hl=pt-BR&gl=BR&ceid=BR:pt-419"
)
MAX_ITEMS_PER_RUN = 5
MAX_SEEN_LINKS = 200
MAX_SEEN_TOPICS = 200
TOPIC_OVERLAP_THRESHOLD = 0.45
STOPWORDS = frozenset({
    "concurso", "concursos", "publico", "publicos", "edital", "editais",
    "vaga", "vagas", "salario", "salarios", "remuneracao", "inicial",
    "mil", "reais", "banca", "para", "com", "sem", "por", "que", "dos",
    "das", "nos", "nas", "uma", "uns", "umas", "sobre", "novo", "nova",
    "novos", "novas", "ate", "apos", "entre", "pode", "ter", "tem", "sao",
    "esta", "como", "mais", "confira", "veja", "saiba", "inscricoes",
    "abertas", "previsto", "prevista", "autorizado", "autorizada", "2026", "2027",
})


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


def _split_title_source(raw_title: str) -> tuple[str, str]:
    """Extract headline and source name from Google News 'Title - Source' format."""
    if " - " in raw_title:
        headline, source = raw_title.rsplit(" - ", 1)
        return headline.strip(), source.strip()
    return raw_title.strip(), "Google News"


def _topic_tokens(raw_title: str) -> list[str]:
    """Extract normalized non-stopword tokens from a headline for topic deduplication."""
    headline, _ = _split_title_source(raw_title)
    ascii_text = unicodedata.normalize("NFKD", headline).encode("ascii", "ignore").decode("ascii").lower()
    words = re.findall(r"[a-z0-9]+", ascii_text)
    return sorted({w for w in words if len(w) >= 3 and w not in STOPWORDS})


def _is_same_topic(tokens: list[str], existing_topics: list[list[str]]) -> bool:
    """Return True if token overlap with any existing topic meets the similarity threshold."""
    if not tokens:
        return False
    token_set = set(tokens)
    for prev in existing_topics:
        prev_set = set(prev)
        denom = min(len(token_set), len(prev_set))
        if denom > 0 and (len(token_set & prev_set) / denom) >= TOPIC_OVERLAP_THRESHOLD:
            return True
    return False


def format_news_message(items: list[dict[str, str]]) -> str:
    """Format RSS items into a clean, visually divided Telegram Markdown message."""
    now_brt = datetime.now(timezone.utc).astimezone().strftime("%d/%m/%Y %H:%M")
    blocks = [
        "📢 *MONITOR CONCURSOS (BACEN & >= R$ 20k)*",
        f"🗓 _{now_brt}_",
        "━━━━━━━━━━━━━━━━━━━━",
    ]
    selected = items[:MAX_ITEMS_PER_RUN]
    for idx, item in enumerate(selected, start=1):
        headline, source = _split_title_source(item["title"])
        safe_headline = _escape_md(headline)
        safe_source = _escape_md(source)
        blocks.append(
            f"\n*{idx}. {safe_headline}*\n"
            f"📰 _Fonte:_ {safe_source}\n"
            f"🔗 [Ler matéria completa]({item['link']})"
        )
        if idx < len(selected):
            blocks.append("\n────────────────────")
    blocks.append("\n━━━━━━━━━━━━━━━━━━━━")
    return "\n".join(blocks)


def send_telegram(bot_token: str, chat_id: str, text: str) -> None:
    """Send a Markdown message to a Telegram chat."""
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    resp = httpx.post(
        url,
        json={
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "Markdown",
            "disable_web_page_preview": True,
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
    seen_topics: list[list[str]] = list(state.get("seen_topics", []))

    unique_items: list[dict[str, str]] = []
    batch_topics: list[list[str]] = []
    for item in items:
        if item["link"] in seen_set:
            continue
        tokens = _topic_tokens(item["title"])
        if _is_same_topic(tokens, seen_topics) or _is_same_topic(tokens, batch_topics):
            continue
        unique_items.append(item)
        if tokens:
            batch_topics.append(tokens)
        if len(unique_items) >= MAX_ITEMS_PER_RUN:
            break

    if not unique_items:
        state["last_run"] = now_iso
        save_state(state)
        return "SEM_NOVIDADES"

    message = format_news_message(unique_items)
    msg_hash = hashlib.sha256(message.encode("utf-8")).hexdigest()
    if msg_hash == state.get("last_hash"):
        state["last_run"] = now_iso
        save_state(state)
        return "DUPLICATE_SKIPPED"

    send_telegram(bot_token, chat_id, message)
    updated_links = (seen_links + [i["link"] for i in unique_items])[-MAX_SEEN_LINKS:]
    updated_topics = (seen_topics + batch_topics)[-MAX_SEEN_TOPICS:]
    save_state({
        "last_hash": msg_hash,
        "last_run": now_iso,
        "seen_links": updated_links,
        "seen_topics": updated_topics,
    })
    return "NOTIFIED"


def main() -> None:
    parser = argparse.ArgumentParser(description="Monitor BACEN e concursos >= R$ 15k via Telegram")
    parser.add_argument("--test", action="store_true", help="Envia mensagem de teste para o Telegram")
    args = parser.parse_args()
    status = run_monitor(test_mode=args.test)
    print(f"[{datetime.now().isoformat(timespec='seconds')}] status={status}")


if __name__ == "__main__":
    main()
