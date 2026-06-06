from fastapi.testclient import TestClient

from backend.main import app
from backend.routes import analogy_routes


client = TestClient(app)


def test_root_returns_api_message():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Technical Analogy Creator API"}


def test_create_analogy_returns_success(monkeypatch):
    monkeypatch.setattr(
        analogy_routes,
        "generate_analogy",
        lambda technical_issue, mode: f"Analogy for {technical_issue} in {mode} mode",
    )

    response = client.post(
        "/analogy",
        json={"technical_issue": "deadlock", "mode": "Developer"},
    )

    assert response.status_code == 200


def test_create_analogy_returns_analogy_string(monkeypatch):
    monkeypatch.setattr(
        analogy_routes,
        "generate_analogy",
        lambda technical_issue, mode: f"Analogy for {technical_issue} in {mode} mode",
    )

    response = client.post(
        "/analogy",
        json={"technical_issue": "deadlock", "mode": "Developer"},
    )

    payload = response.json()

    assert "analogy" in payload
    assert isinstance(payload["analogy"], str)
    assert "deadlock" in payload["analogy"]
    assert "Prompt Used:" not in payload["analogy"]


def test_create_analogy_returns_502_when_generation_fails(monkeypatch):
    def raise_error(technical_issue, mode):
        raise analogy_routes.OpenAIServiceError("boom")

    monkeypatch.setattr(analogy_routes, "generate_analogy", raise_error)

    response = client.post(
        "/analogy",
        json={"technical_issue": "deadlock", "mode": "Developer"},
    )

    assert response.status_code == 502
    assert response.json() == {"detail": "Analogy generation failed"}


def test_create_analogy_requires_mode():
    response = client.post("/analogy", json={"technical_issue": "deadlock"})

    assert response.status_code == 422


def test_create_analogy_rejects_empty_payload():
    response = client.post("/analogy", json={})

    assert response.status_code == 422
