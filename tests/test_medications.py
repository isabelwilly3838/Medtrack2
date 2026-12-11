from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_add_medication():
    r = client.post("/medications", json={"name": "Ibuprofen", "times": ["09:00", "21:00"]})
    assert r.status_code == 201
    names = [m["name"] for m in client.get("/medications").json()]
    assert "Ibuprofen" in names


def test_rejects_invalid_time():
    r = client.post("/medications", json={"name": "Ibuprofen", "times": ["25:99"]})
    assert r.status_code == 422


def test_rejects_missing_name():
    r = client.post("/medications", json={"times": ["09:00"]})
    assert r.status_code == 422
