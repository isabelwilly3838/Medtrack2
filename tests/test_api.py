from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_doses_due_endpoint():
    response = client.get("/doses/due")
    assert response.status_code == 200
    for dose in response.json():
        assert set(dose) == {"name", "time"}
