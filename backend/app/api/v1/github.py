from fastapi import APIRouter, Header, HTTPException, Path

from app.api.v1.knowledge import _authorize
from app.core.config import get_settings
from app.github.collector import GitHubSourceCollector, GitHubSourceError
from app.knowledge.service import KnowledgeIndex
from app.knowledge.store import SQLiteKnowledgeStore

router = APIRouter(prefix="/github", tags=["GitHub Intelligence"])


@router.post("/repositories/{repository:path}/index")
def index_github_repository(
    repository: str = Path(description="Repository in owner/name format."),
    x_api_key: str | None = Header(default=None),
) -> dict[str, int | str]:
    _authorize(x_api_key)
    settings = get_settings()
    allowed = {item.strip() for item in settings.github_allowed_repositories.split(",") if item.strip()}
    if not allowed:
        raise HTTPException(status_code=503, detail="GitHub indexing is disabled: configure RICO_GITHUB_ALLOWED_REPOSITORIES.")
    collector = GitHubSourceCollector(
        index=KnowledgeIndex(SQLiteKnowledgeStore(settings.knowledge_db_path)),
        allowed_repositories=allowed,
        token=settings.github_token,
        max_files=settings.github_max_files,
    )
    try:
        return collector.collect(repository)
    except GitHubSourceError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail="GitHub source acquisition failed.") from exc
    finally:
        collector.close()
