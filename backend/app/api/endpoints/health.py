"""Health check endpoint for SurfaceAI Backend."""

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.config import Settings, get_settings

router = APIRouter()


class HealthResponse(BaseModel):
    """Response schema returned by the health check endpoint."""

    status: str = Field(..., examples=["healthy"])
    application: str = Field(..., examples=["SurfaceAI Backend"])
    version: str = Field(..., examples=["1.0.0"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Check backend health",
    description="Returns the current health status, application name, and API version.",
    tags=["Health"],
)
def health_check(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Report basic service health metadata."""
    return HealthResponse(
        status="healthy",
        application=settings.app_name,
        version=settings.app_version,
    )
