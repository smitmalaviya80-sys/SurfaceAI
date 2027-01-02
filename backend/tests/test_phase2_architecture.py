"""Phase 2 architecture verification tests (structure, imports, no circular refs)."""

from importlib import import_module
from pathlib import Path

from fastapi import APIRouter
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parent.parent

REQUIRED_DIRS = (
    "app/api/v1/endpoints",
    "app/core",
    "app/models",
    "app/schemas",
    "app/services",
    "app/database",
    "app/dependencies",
    "storage/uploads",
    "storage/processed",
    "tests",
)

V1_ENDPOINT_MODULES = (
    "app.api.v1.endpoints.auth",
    "app.api.v1.endpoints.inspections",
    "app.api.v1.endpoints.predictions",
    "app.api.v1.endpoints.analytics",
    "app.api.v1.endpoints.reports",
)

LAYER_PACKAGES = (
    "app.api.v1",
    "app.api.v1.endpoints",
    "app.core",
    "app.models",
    "app.schemas",
    "app.services",
    "app.database",
    "app.dependencies",
)


def test_phase2_folder_structure_exists() -> None:
    """All required Phase 2 architecture directories exist."""
    missing = [d for d in REQUIRED_DIRS if not (BACKEND_DIR / d).is_dir()]
    assert not missing, f"Missing architecture directories: {missing}"


def test_phase2_documentation_and_ci_exist() -> None:
    """Architecture documentation, README, and CI workflow exist."""
    assert (BACKEND_DIR / "README.md").is_file()
    assert (BACKEND_DIR / "ARCHITECTURE.md").is_file()
    assert (BACKEND_DIR.parent / ".github" / "workflows" / "backend-ci.yml").is_file()


def test_phase2_layer_packages_import_cleanly() -> None:
    """All architecture layer packages import without errors or circular imports."""
    for module_name in LAYER_PACKAGES:
        module = import_module(module_name)
        assert module is not None


def test_phase2_v1_endpoint_routers_valid() -> None:
    """All v1 endpoint modules import cleanly and expose an APIRouter."""
    for module_name in V1_ENDPOINT_MODULES:
        module = import_module(module_name)
        assert hasattr(module, "router"), f"{module_name} missing 'router'"
        assert isinstance(module.router, APIRouter)


def test_phase1_health_and_docs_preserved() -> None:
    """Existing Phase 1 health endpoint and OpenAPI docs remain functional."""
    from app.main import app

    client = TestClient(app)
    health = client.get("/api/health")
    assert health.status_code == 200
    assert health.json() == {
        "status": "healthy",
        "application": "SurfaceAI Backend",
        "version": "1.0.0",
    }
    assert client.get("/docs").status_code == 200
