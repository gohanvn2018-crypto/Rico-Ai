from app.knowledge.chunker import chunk_document
from app.knowledge.models import SearchHit, SourceDocument
from app.knowledge.store import SQLiteKnowledgeStore


class KnowledgeIndex:
    def __init__(self, store: SQLiteKnowledgeStore):
        self.store = store

    def ingest(self, document: SourceDocument) -> int:
        chunks = chunk_document(document)
        return self.store.upsert_chunks(chunks)

    def search(self, query: str, limit: int = 10) -> list[SearchHit]:
        return self.store.search(query, limit)
