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
        {"title": "Edital Bacen FGV publicado", "link": "https://example.com/bacen", "pub_date": "Sun, 06 Dec 2026"}
    ]
    with patch.object(mc, "query_google_news_rss", return_value=sample_items), \
         patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "NOTIFIED"
        mock_tg.assert_called_once()
        assert "Edital Bacen FGV publicado" in mock_tg.call_args[0][2]

    with patch.object(mc, "query_google_news_rss", return_value=sample_items), \
         patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "SEM_NOVIDADES"
        mock_tg.assert_not_called()
