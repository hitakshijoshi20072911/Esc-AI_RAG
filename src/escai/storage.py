from __future__ import annotations

import json
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator


class SQLiteStore:
    def __init__(self, database_path: Path):
        self.database_path = database_path
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        try:
            connection.execute("PRAGMA journal_mode=WAL")
            connection.execute("PRAGMA foreign_keys=ON")
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def initialize(self) -> None:
        with self.connect() as db:
            db.executescript(
                """
                CREATE TABLE IF NOT EXISTS runs (
                    run_id TEXT PRIMARY KEY,
                    created_at TEXT NOT NULL,
                    inject_type TEXT NOT NULL,
                    scenario TEXT NOT NULL,
                    output TEXT NOT NULL,
                    payload_json TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS feedback (
                    feedback_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL REFERENCES runs(run_id) ON DELETE CASCADE,
                    created_at TEXT NOT NULL,
                    rating TEXT NOT NULL CHECK (rating IN ('up', 'down')),
                    comment TEXT NOT NULL DEFAULT ''
                );
                CREATE INDEX IF NOT EXISTS idx_runs_created_at ON runs(created_at DESC);
                CREATE INDEX IF NOT EXISTS idx_feedback_run_id ON feedback(run_id);
                """
            )

    def save_run(self, payload: dict[str, Any]) -> str:
        run_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()
        with self.connect() as db:
            db.execute(
                "INSERT INTO runs(run_id, created_at, inject_type, scenario, output, payload_json) VALUES (?, ?, ?, ?, ?, ?)",
                (
                    run_id,
                    created_at,
                    payload["inject_type"],
                    payload["scenario"],
                    payload["output"],
                    json.dumps(payload, ensure_ascii=False),
                ),
            )
        return run_id

    def add_feedback(self, run_id: str, rating: str, comment: str) -> str:
        feedback_id = str(uuid.uuid4())
        with self.connect() as db:
            exists = db.execute("SELECT 1 FROM runs WHERE run_id = ?", (run_id,)).fetchone()
            if exists is None:
                raise KeyError("Run not found")
            db.execute(
                "INSERT INTO feedback(feedback_id, run_id, created_at, rating, comment) VALUES (?, ?, ?, ?, ?)",
                (feedback_id, run_id, datetime.now(timezone.utc).isoformat(), rating, comment),
            )
        return feedback_id

    def history(self, limit: int = 20) -> list[dict[str, Any]]:
        with self.connect() as db:
            rows = db.execute(
                "SELECT run_id, created_at, inject_type, scenario, output, payload_json FROM runs ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        result = []
        for row in rows:
            item = json.loads(row["payload_json"])
            item["run_id"] = row["run_id"]
            item["created_at"] = row["created_at"]
            result.append(item)
        return result
