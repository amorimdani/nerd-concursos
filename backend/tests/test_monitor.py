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
    monkeypatch.setenv("GEMINI_API_KEY", "fake-key")

    with patch.object(mc, "query_gemini_with_search", return_value="SEM_NOVIDADES"), \
         patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "SEM_NOVIDADES"
        mock_tg.assert_not_called()

    news = "🚨 *ATUALIZAÇÃO CONCURSOS*\n\n📌 Edital publicado!"
    with patch.object(mc, "query_gemini_with_search", return_value=news), \
         patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "NOTIFIED"
        mock_tg.assert_called_once_with("fake-token", "12345", news)

    with patch.object(mc, "query_gemini_with_search", return_value=news), \
         patch.object(mc, "send_telegram") as mock_tg:
        assert mc.run_monitor() == "DUPLICATE_SKIPPED"
        mock_tg.assert_not_called()
