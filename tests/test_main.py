from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_ping():
    response = client.get("/ping")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_guess_correctly():
    # Sabemos que la imagen ID 1 es is_ai=False (Humano)
    # Si enviamos guess=False, deberíamos ganar (won=True)
    response = client.post("/api/guess", json={"id": 1, "guess": False})

    assert response.status_code == 200
    assert response.json()["won"] == True


def test_guess_incorrectly():
    # Si para la imagen ID 1 decimos que es IA (guess=True), debemos perder
    response = client.post("/api/guess", json={"id": 1, "guess": True})

    assert response.status_code == 200
    assert response.json()["won"] == False
