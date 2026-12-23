from datetime import datetime, timezone
from pydantic import BaseModel, Field, HttpUrl


class SourceDocument(BaseModel):
    repository: str = Field(min_length=3, max_length=200)
    revision: str = Field(min_length=1, max_length=128)
    path: str = Field(min_length=1, max_length=1024)
    content: str = Field(min_length=1, max_length=1_000_000)
    source_uri: str | None = None
    license_id: str | None = Field(default=None, max_length=100)
    retrieved_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeChunk(BaseModel):
    chunk_id: str
    repository: str
    revision: str
    path: str
    source_uri: str | None = None
    license_id: str | None = None
    content_hash: str
    chunk_index: int
    start_line: int
    end_line: int
    content: str
    retrieved_at: datetime
    trust_boundary: str = "untrusted_repository_content"


class SearchHit(BaseModel):
    repository: str
    revision: str
    path: str
    source_uri: str | None
    license_id: str | None
    start_line: int
    end_line: int
    content: str
    retrieved_at: datetime
