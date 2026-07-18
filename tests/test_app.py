import sys
import os

sys.path.append(os.path.abspath("app"))

from app import app


client = app.test_client()


def test_home():
    response = client.get("/")
    assert response.status_code == 200

    data = response.get_json()
    assert "message" in data


def test_health():
    response = client.get("/health")
    assert response.status_code == 200

    data = response.get_json()
    assert data["status"] == "UP"


def test_version():
    response = client.get("/version")
    assert response.status_code == 200

    data = response.get_json()
    assert "version" in data
