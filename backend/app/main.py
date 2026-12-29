"""FastAPI application initialization for SurfaceAI Backend."""

from fastapi import FastAPI

from app.api.endpoints.health import router as health_router
from app.config import Settings, get_settings

API_DESCRIPTION = (
    "Backend API service for SurfaceAI, an AI-powered steel surface defect "
    "detection system."
)

OPENAPI_TAGS = [
    {
        "name": "Health",
        "description": "Service health and availability checks.",
    },
]


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure a FastAPI application instance."""
    active_settings = settings if settings is not None else get_settings()

    application = FastAPI(
        title=active_settings.app_name,
        version=active_settings.app_version,
        description=API_DESCRIPTION,
        debug=active_settings.debug,
        openapi_tags=OPENAPI_TAGS,
    )

    if settings is not None:
        application.dependency_overrides[get_settings] = lambda: active_settings

    application.include_router(health_router, prefix="/api")
    return application


app = create_app()
