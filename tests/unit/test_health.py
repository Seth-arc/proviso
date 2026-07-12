from collections.abc import Mapping

from fastapi.testclient import TestClient

from app.health import DependencyState
from app.main import app


class HealthyDependencies:
    async def check(self) -> Mapping[str, DependencyState]:
        return {
            "database": DependencyState(status="up"),
            "redis": DependencyState(status="up"),
            "object_store": DependencyState(status="up"),
        }


class MissingDatabase:
    async def check(self) -> Mapping[str, DependencyState]:
        return {
            "database": DependencyState(status="down", reason="connection_failed"),
            "redis": DependencyState(status="up"),
            "object_store": DependencyState(status="up"),
        }


def test_live_returns_versioned_typed_success() -> None:
    with TestClient(app) as client:
        response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {
        "schema_version": "1.0",
        "service": "proviso-api",
        "version": "0.1.0",
        "status": "ok",
        "request_id": response.headers["X-Request-ID"],
    }


def test_request_id_is_preserved_in_header_and_body() -> None:
    request_id = "req-test-health-001"

    with TestClient(app) as client:
        response = client.get("/health/live", headers={"X-Request-ID": request_id})

    assert response.headers["X-Request-ID"] == request_id
    assert response.json()["request_id"] == request_id


def test_ready_fails_closed_when_a_dependency_is_missing() -> None:
    original_checker = app.state.dependency_checker
    app.state.dependency_checker = MissingDatabase()

    try:
        with TestClient(app) as client:
            response = client.get("/health/ready")
    finally:
        app.state.dependency_checker = original_checker

    assert response.status_code == 503
    payload = response.json()
    assert payload["schema_version"] == "1.0"
    assert payload["status"] == "degraded"
    assert payload["dependencies"]["database"] == {
        "status": "down",
        "reason": "connection_failed",
    }
    assert payload["dependencies"]["redis"] == {"status": "up", "reason": None}


def test_ready_succeeds_only_when_all_dependencies_are_available() -> None:
    original_checker = app.state.dependency_checker
    app.state.dependency_checker = HealthyDependencies()

    try:
        with TestClient(app) as client:
            response = client.get("/health/ready")
    finally:
        app.state.dependency_checker = original_checker

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
