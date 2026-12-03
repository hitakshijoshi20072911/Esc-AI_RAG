from __future__ import annotations

import pytest

from escai.storage import SQLiteStore


def test_sqlite_run_history_and_feedback_are_persistent(tmp_path):
    database = tmp_path / "nested" / "escai.sqlite3"
    store = SQLiteStore(database)
    payload = {
        "inject_type": "INTREP",
        "scenario": "Fictional exercise scenario",
        "output": "A draft report",
        "validation": {"passed": True},
    }

    run_id = store.save_run(payload)
    assert run_id
    history = store.history(limit=5)
    assert len(history) == 1
    assert history[0]["run_id"] == run_id
    assert history[0]["output"] == "A draft report"

    feedback_id = store.add_feedback(run_id, "up", "Useful structure")
    assert feedback_id

    restarted_store = SQLiteStore(database)
    assert restarted_store.history(limit=5)[0]["run_id"] == run_id


def test_sqlite_feedback_rejects_unknown_run(tmp_path):
    store = SQLiteStore(tmp_path / "escai.sqlite3")
    with pytest.raises(KeyError, match="Run not found"):
        store.add_feedback("missing-run", "down", "Not useful")
