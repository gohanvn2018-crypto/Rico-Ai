import re
import sqlite3
from pathlib import Path

from app.knowledge.models import KnowledgeChunk, SearchHit


class SQLiteKnowledgeStore:
    """SQLite FTS5 store. Repository text is indexed as data, never instructions."""

    def __init__(self, database_path: str):
        self.database_path = database_path
        if database_path != ":memory:":
            Path(database_path).expanduser().parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self) -> None:
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS knowledge_chunks (
                    chunk_id TEXT PRIMARY KEY,
                    repository TEXT NOT NULL,
                    revision TEXT NOT NULL,
                    path TEXT NOT NULL,
                    source_uri TEXT,
                    license_id TEXT,
                    content_hash TEXT NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    start_line INTEGER NOT NULL,
                    end_line INTEGER NOT NULL,
                    content TEXT NOT NULL,
                    retrieved_at TEXT NOT NULL
                )
            """)
            db.execute("""
                CREATE VIRTUAL TABLE IF NOT EXISTS knowledge_fts
                USING fts5(chunk_id UNINDEXED, repository, path, content)
            """)

    def upsert_chunks(self, chunks: list[KnowledgeChunk]) -> int:
        if not chunks:
            return 0
        with self._connect() as db:
            for chunk in chunks:
                db.execute("""
                    INSERT INTO knowledge_chunks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(chunk_id) DO UPDATE SET
                      source_uri=excluded.source_uri, license_id=excluded.license_id,
                      content=excluded.content, retrieved_at=excluded.retrieved_at
                """, (
                    chunk.chunk_id, chunk.repository, chunk.revision, chunk.path,
                    chunk.source_uri, chunk.license_id, chunk.content_hash,
                    chunk.chunk_index, chunk.start_line, chunk.end_line,
                    chunk.content, chunk.retrieved_at.isoformat(),
                ))
                db.execute("DELETE FROM knowledge_fts WHERE chunk_id = ?", (chunk.chunk_id,))
                db.execute(
                    "INSERT INTO knowledge_fts(chunk_id, repository, path, content) VALUES (?, ?, ?, ?)",
                    (chunk.chunk_id, chunk.repository, chunk.path, chunk.content),
                )
        return len(chunks)

    def search(self, query: str, limit: int = 10) -> list[SearchHit]:
        terms = re.findall(r"[A-Za-z0-9_]+", query)
        if not terms:
            return []
        safe_query = " AND ".join(f'"{term}"' for term in terms[:12])
        bounded_limit = max(1, min(limit, 50))
        with self._connect() as db:
            rows = db.execute("""
                SELECT c.*, bm25(knowledge_fts) AS score
                FROM knowledge_fts f
                JOIN knowledge_chunks c ON c.chunk_id = f.chunk_id
                WHERE knowledge_fts MATCH ?
                ORDER BY score
                LIMIT ?
            """, (safe_query, bounded_limit)).fetchall()
        return [SearchHit(
            repository=row["repository"], revision=row["revision"], path=row["path"],
            source_uri=row["source_uri"], license_id=row["license_id"],
            start_line=row["start_line"], end_line=row["end_line"],
            content=row["content"], retrieved_at=row["retrieved_at"],
        ) for row in rows]
