"""SQLite helpers for the student database practice project."""
import sqlite3
from pathlib import Path

SQL_DIR = Path(__file__).resolve().parent / "sql"


def connect(path=":memory:"):
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize(connection):
    """Create and populate an empty database."""
    for filename in ("schema.sql", "seed.sql"):
        connection.executescript((SQL_DIR / filename).read_text(encoding="utf-8"))


def named_queries():
    """Load the named SELECT statements in queries.sql."""
    queries: dict[str, list[str]] = {}
    current = None
    for line in (SQL_DIR / "queries.sql").read_text(encoding="utf-8").splitlines():
        if line.startswith("-- name: "):
            current = line.removeprefix("-- name: ").strip()
            if current in queries:
                raise ValueError(f"Duplicate query name: {current}")
            queries[current] = []
        elif current and not line.lstrip().startswith("--"):
            queries[current].append(line)
    return {name: "\n".join(lines).strip() for name, lines in queries.items()}
