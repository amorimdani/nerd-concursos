"""Unit tests for scripts/monitor_concursos.py (mocked HTTP)."""

import sys
from pathlib import Path
from unittest.mock import patch

SCRIPTS_DIR = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import monitor_concursos as mc  # noqa: E402


def test_monitor_silence_and_notification(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(mc, "STATE_PATH", tmp_path / "state.json")
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "fake-token")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "12345")

    with patch.object(mc, "query_google_news_rss", return_value=[]), \
         patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "SEM_NOVIDADES"
        mock_tg.assert_not_called()

    sample_items = [
        {"title": "Edital Bacen FGV publicado em dezembro - Folha Dirigida", "link": "https://example.com/bacen-1", "pub_date": "Sun, 06 Dec 2026"},
        {"title": "Concurso Bacen FGV tem edital publicado em dezembro - Gran", "link": "https://example.com/bacen-2", "pub_date": "Sun, 06 Dec 2026"},
        {"title": "Receita Federal autoriza Auditor com salario de 21 mil - Direcao", "link": "https://example.com/rfb", "pub_date": "Sun, 06 Dec 2026"},
    ]
    with patch.object(mc, "query_google_news_rss", return_value=sample_items), \
         patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "NOTIFIED"
        mock_tg.assert_called_once()
        sent = mock_tg.call_args[0][2]
        assert "*1. Edital Bacen FGV publicado em dezembro*" in sent
        assert "Gran" not in sent  # same topic deduplicated
        assert "*2. Receita Federal autoriza Auditor com salario de 21 mil*" in sent
        assert "────────────────────" in sent

    with patch.object(mc, "query_google_news_rss", return_value=[
        {"title": "Novo link sobre Edital Bacen FGV em dezembro - Estrategia", "link": "https://example.com/bacen-3", "pub_date": "Sun, 06 Dec 2026"},
    ]), patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "SEM_NOVIDADES"
        mock_tg.assert_not_called()
