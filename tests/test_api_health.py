from fastapi.testclient import TestClient

from backend.server import app


def test_health_works_without_database():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["database"]["status"] in {"unavailable", "configured"}
