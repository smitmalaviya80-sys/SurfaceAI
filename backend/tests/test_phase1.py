"""Automated test suite for SurfaceAI Backend Phase 1 setup (TC01-TC10)."""

from importlib import import_module, metadata

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

REQUIRED_PACKAGES = (
    "fastapi",
    "uvicorn",
    "pydantic",
    "pydantic-settings",
    "python-dotenv",
    "pytest",
    "httpx",
)


@pytest.fixture()
def client() -> TestClient:
    """Provide a FastAPI TestClient wired to the application."""
    from app.main import app

    return TestClient(app)


def test_tc01_application_imports_successfully() -> None:
    """TC01: Application module imports without errors."""
    module = import_module("app.main")
    assert hasattr(module, "app")
    assert hasattr(module, "create_app")


def test_tc02_fastapi_application_initializes() -> None:
    """TC02: FastAPI application initializes with expected metadata."""
    from app.main import create_app

    instance = create_app()
    assert isinstance(instance, FastAPI)
    assert instance.title == "SurfaceAI Backend"
    assert instance.version == "1.0.0"


def test_tc03_health_endpoint_returns_http_200(client: TestClient) -> None:
    """TC03: GET /api/health returns HTTP 200 OK."""
    response = client.get("/api/health")
    assert response.status_code == 200


def test_tc04_health_response_contains_correct_status(client: TestClient) -> None:
    """TC04: Health response contains status='healthy'."""
    response = client.get("/api/health")
    assert response.json()["status"] == "healthy"


def test_tc05_health_response_contains_correct_application_name(client: TestClient) -> None:
    """TC05: Health response contains application='SurfaceAI Backend'."""
    response = client.get("/api/health")
    assert response.json()["application"] == "SurfaceAI Backend"


def test_tc06_health_response_contains_correct_version(client: TestClient) -> None:
    """TC06: Health response contains version='1.0.0'."""
    response = client.get("/api/health")
    assert response.json()["version"] == "1.0.0"


def test_tc07_invalid_endpoint_returns_http_404(client: TestClient) -> None:
    """TC07: Requesting a non-existent endpoint returns HTTP 404."""
    response = client.get("/api/non-existent-endpoint")
    assert response.status_code == 404


def test_tc08_api_documentation_endpoint_is_accessible(client: TestClient) -> None:
    """TC08: Swagger UI (/docs) and OpenAPI schema (/openapi.json) are accessible."""
    docs_response = client.get("/docs")
    assert docs_response.status_code == 200
    assert "text/html" in docs_response.headers["content-type"]

    openapi_response = client.get("/openapi.json")
    assert openapi_response.status_code == 200
    schema = openapi_response.json()
    assert schema["info"]["title"] == "SurfaceAI Backend"
    assert "/api/health" in schema["paths"]


def test_tc09_configuration_loads_successfully(monkeypatch: pytest.MonkeyPatch) -> None:
    """TC09: Configuration loads defaults and respects environment variable overrides."""
    from app.config import Settings, get_settings

    get_settings.cache_clear()
    default_settings = Settings(_env_file=None)
    assert default_settings.app_name == "SurfaceAI Backend"
    assert default_settings.app_version == "1.0.0"
    assert default_settings.debug is False
    assert default_settings.port == 8000

    monkeypatch.setenv("APP_NAME", "SurfaceAI Test Instance")
    monkeypatch.setenv("APP_VERSION", "9.9.9")
    monkeypatch.setenv("PORT", "9000")
    override_settings = Settings(_env_file=None)
    assert override_settings.app_name == "SurfaceAI Test Instance"
    assert override_settings.app_version == "9.9.9"
    assert override_settings.port == 9000
    get_settings.cache_clear()


def test_tc10_required_dependencies_are_installed() -> None:
    """TC10: All required Phase 1 packages are installed in the active environment."""
    missing: list[str] = []
    for package_name in REQUIRED_PACKAGES:
        try:
            metadata.version(package_name)
        except metadata.PackageNotFoundError:
            missing.append(package_name)

    assert not missing, f"Missing required packages: {missing}"
