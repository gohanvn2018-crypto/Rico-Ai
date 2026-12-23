from fastapi import APIRouter, Header, HTTPException, Path, Query

from app.api.v1.knowledge import _authorize
from app.core.config import get_settings
from app.github.collector import GitHubSourceCollector, GitHubSourceError
from app.knowledge.service import KnowledgeIndex
from app.knowledge.store import SQLiteKnowledgeStore

router = APIRouter(prefix="/github", tags=["GitHub Intelligence"])


def _collector() -> GitHubSourceCollector:
    settings = get_settings()
    allowed = {item.strip() for item in settings.github_allowed_repositories.split(",") if item.strip()}
    if not allowed:
        raise HTTPException(status_code=503, detail="GitHub indexing is disabled: configure RICO_GITHUB_ALLOWED_REPOSITORIES.")
    return GitHubSourceCollector(
        index=KnowledgeIndex(SQLiteKnowledgeStore(settings.knowledge_db_path)),
        allowed_repositories=allowed,
        token=settings.github_token,
        max_files=settings.github_max_files,
    )


@router.get("/repositories/{repository:path}/refs")
def discover_repository_refs(
    repository: str = Path(description="Repository in owner/name format."),
    commit_limit: int = Query(default=20, ge=1, le=50),
    x_api_key: str | None = Header(default=None),
) -> dict:
    """List bounded branch/tag/recent-commit metadata; never fetches source blobs."""
    _authorize(x_api_key)
    collector = _collector()
    try:
        return collector.discover_refs(repository, commit_limit=commit_limit)
    except GitHubSourceError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail="GitHub reference discovery failed.") from exc
    finally:
        collector.close()


@router.post("/repositories/{repository:path}/index")
def index_github_repository(
    repository: str = Path(description="Repository in owner/name format."),
    x_api_key: str | None = Header(default=None),
) -> dict[str, int | str]:
    _authorize(x_api_key)
    collector = _collector()
    try:
        return collector.collect(repository)
    except GitHubSourceError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail="GitHub source acquisition failed.") from exc
    finally:
        collector.close()
