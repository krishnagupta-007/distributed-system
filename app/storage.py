"""SQLite-backed key/value storage."""
import sqlite3
from pathlib import Path
from threading import Lock
from typing import Any

class Storage:
    def __init__(self, database_path: str) -> None:
        self.database_path = database_path
        Path(database_path).parent.mkdir(parents=True, exist_ok=True)
        self._lock = Lock()
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS records (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                version INTEGER NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.database_path, timeout=10)
        db.row_factory = sqlite3.Row
        return db

    def put(self, key: str, value: str, version: int | None = None) -> int:
        with self._lock, self._connect() as db:
            row = db.execute("SELECT version FROM records WHERE key=?", (key,)).fetchone()
            next_version = version if version is not None else (row["version"] + 1 if row else 1)
            if row and version is not None and version < row["version"]:
                return int(row["version"])
            db.execute("""INSERT INTO records(key,value,version,updated_at)
                VALUES(?,?,?,CURRENT_TIMESTAMP)
                ON CONFLICT(key) DO UPDATE SET value=excluded.value,
                version=excluded.version, updated_at=CURRENT_TIMESTAMP""",
                (key, value, next_version))
            return next_version

    def get(self, key: str) -> dict[str, Any] | None:
        with self._connect() as db:
            row = db.execute("SELECT key,value,version FROM records WHERE key=?", (key,)).fetchone()
        return dict(row) if row else None

    def count(self) -> int:
        with self._connect() as db:
            return int(db.execute("SELECT COUNT(*) FROM records").fetchone()[0])
