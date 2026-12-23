import hashlib
from datetime import datetime, timezone

from app.knowledge.models import KnowledgeChunk, SourceDocument


def chunk_document(document: SourceDocument, max_lines: int = 80, overlap: int = 10) -> list[KnowledgeChunk]:
    """Split source text into deterministic, line-addressable chunks."""
    if max_lines < 1 or overlap < 0 or overlap >= max_lines:
        raise ValueError("Require max_lines >= 1 and 0 <= overlap < max_lines")

    lines = document.content.splitlines()
    if not lines:
        return []

    digest = hashlib.sha256(document.content.encode("utf-8")).hexdigest()
    retrieved_at = document.retrieved_at or datetime.now(timezone.utc)
    chunks: list[KnowledgeChunk] = []
    start = 0
    while start < len(lines):
        end = min(start + max_lines, len(lines))
        body = "\n".join(lines[start:end])
        identity = f"{document.repository}:{document.revision}:{document.path}:{start + 1}:{digest}"
        chunk_id = hashlib.sha256(identity.encode("utf-8")).hexdigest()
        chunks.append(KnowledgeChunk(
            chunk_id=chunk_id,
            repository=document.repository,
            revision=document.revision,
            path=document.path,
            source_uri=document.source_uri,
            license_id=document.license_id,
            content_hash=digest,
            chunk_index=len(chunks),
            start_line=start + 1,
            end_line=end,
            content=body,
            retrieved_at=retrieved_at,
        ))
        if end == len(lines):
            break
        start = end - overlap
    return chunks
