from fastapi.testclient import TestClient

from backend.main import app
import os
from dotenv import load_dotenv

load_dotenv()

TEST_USERNAME = os.getenv("ADMIN_USERNAME")
TEST_PASSWORD = os.getenv("ADMIN_PASSWORD")

client = TestClient(app)


def test_login():

    response = client.post(
        "/login",
        data={
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data