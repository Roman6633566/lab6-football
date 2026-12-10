from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_add_match():
    response = client.post("/matches/", json={"id": 1, "home_team": "Спартак", "away_team": "Зенит", "home_score": 2, "away_score": 1})
    assert response.status_code == 200
    assert response.json()["home_team"] == "Спартак"

def test_get_matches():
    response = client.get("/matches/")
    assert response.status_code == 200
    assert len(response.json()) > 0