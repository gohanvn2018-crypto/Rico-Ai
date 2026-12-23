from datetime import datetime, timezone

from app.knowledge.chunker import chunk_document
from app.knowledge.models import SourceDocument
from app.knowledge.service import KnowledgeIndex
from app.knowledge.store import SQLiteKnowledgeStore


def make_document(content: str = "def greet():\n    return 'hello'\n") -> SourceDocument:
    return SourceDocument(
        repository="owner/repo", revision="abc123", path="src/main.py",
        content=content, source_uri="https://github.com/owner/repo/blob/abc123/src/main.py",
        license_id="MIT", retrieved_at=datetime.now(timezone.utc),
    )


def test_chunker_preserves_line_ranges_and_overlap():
    doc = make_document("\n".join(f"line_{i}" for i in range(1, 11)))
    chunks = chunk_document(doc, max_lines=4, overlap=1)
    assert [(c.start_line, c.end_line) for c in chunks] == [(1, 4), (4, 7), (7, 10)]


def test_index_persists_and_returns_source_provenance(tmp_path):
    path = str(tmp_path / "knowledge.sqlite3")
    index = KnowledgeIndex(SQLiteKnowledgeStore(path))
    assert index.ingest(make_document()) == 1

    reopened = KnowledgeIndex(SQLiteKnowledgeStore(path))
    hits = reopened.search("greet hello")
    assert len(hits) == 1
    assert hits[0].repository == "owner/repo"
    assert hits[0].revision == "abc123"
    assert hits[0].path == "src/main.py"
    assert hits[0].license_id == "MIT"
    assert hits[0].start_line == 1


def test_search_treats_query_as_terms_not_fts_syntax(tmp_path):
    index = KnowledgeIndex(SQLiteKnowledgeStore(str(tmp_path / "safe-query.sqlite3")))
    index.ingest(make_document())
    assert index.search("greet OR unrelated") == []


def test_empty_document_produces_no_chunks():
    doc = make_document("")
    assert chunk_document(doc) == []
