from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_homepage_returns_200():
    response = client.get("/")
    assert response.status_code == 200
    assert "Academic Result Verification" in response.text
