import hmac
from fastapi import APIRouter, Header, HTTPException, Query

from app.core.config import get_settings
from app.knowledge.models import SearchHit, SourceDocument
from app.knowledge.service import KnowledgeIndex
from app.knowledge.store import SQLiteKnowledgeStore

router = APIRouter(prefix="/knowledge", tags=["Knowledge"])


def _authorize(api_key: str | None) -> None:
    expected = get_settings().knowledge_api_key
    if not expected:
        raise HTTPException(status_code=503, detail="Knowledge API is disabled: configure RICO_KNOWLEDGE_API_KEY.")
    if not api_key or not hmac.compare_digest(api_key, expected):
        raise HTTPException(status_code=401, detail="Invalid or missing API key.")


def _index() -> KnowledgeIndex:
    settings = get_settings()
    return KnowledgeIndex(SQLiteKnowledgeStore(settings.knowledge_db_path))


@router.post("/documents", status_code=202)
def ingest_document(document: SourceDocument, x_api_key: str | None = Header(default=None)) -> dict[str, int | str]:
    _authorize(x_api_key)
    count = _index().ingest(document)
    return {"status": "indexed", "chunks": count}


@router.get("/search", response_model=list[SearchHit])
def search_knowledge(
    q: str = Query(min_length=1, max_length=500),
    limit: int = Query(default=10, ge=1, le=50),
    x_api_key: str | None = Header(default=None),
) -> list[SearchHit]:
    _authorize(x_api_key)
    return _index().search(q, limit)
