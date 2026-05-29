from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_root_returns_api_message():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Technical Analogy Creator API"}


def test_create_analogy_returns_success():
    response = client.post("/analogy", json={"technical_issue": "deadlock"})

    assert response.status_code == 200


def test_create_analogy_returns_analogy_string():
    response = client.post("/analogy", json={"technical_issue": "deadlock"})

    payload = response.json()

    assert "analogy" in payload
    assert isinstance(payload["analogy"], str)
    assert "deadlock" in payload["analogy"]
