from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["System"])


@router.get("/status")
def get_system_status() -> dict[str, str]:
    settings = get_settings()
    return {
        "application": settings.app_name,
        "environment": settings.app_env,
        "version": settings.app_version,
        "implementation_status": "foundation",
    }
