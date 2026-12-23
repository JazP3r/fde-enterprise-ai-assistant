from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "UP"


def test_submit_valid_request():
    response = client.post(
        "/api/v1/assistant/requests",
        json={"question": "Explain cloud architecture"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "RECEIVED"
    assert data["request_id"] is not None


def test_reject_short_question():
    response = client.post(
        "/api/v1/assistant/requests",
        json={"question": "Hi"}
    )

    assert response.status_code == 422


def test_reject_missing_question():
    response = client.post(
        "/api/v1/assistant/requests",
        json={}
    )

    assert response.status_code == 422