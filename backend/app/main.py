from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.github import router as github_router
from app.api.v1.knowledge import router as knowledge_router
from app.api.v1.system import router as system_router
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Rico AI API with persistent lexical indexing and opt-in, read-only GitHub source acquisition.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-API-Key"],
)


@app.get("/health", tags=["Operations"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "rico-ai-api"}


@app.get("/ready", tags=["Operations"])
def readiness() -> dict[str, str]:
    # This checks application process readiness only. Database readiness
    # will be added when the production database module is implemented.
    return {"status": "ready", "checks": "application-only"}


@app.get("/version", tags=["Operations"])
def version() -> dict[str, str]:
    return {"version": settings.app_version}


app.include_router(system_router, prefix="/api/v1/system")
app.include_router(knowledge_router, prefix="/api/v1")
app.include_router(github_router, prefix="/api/v1")
