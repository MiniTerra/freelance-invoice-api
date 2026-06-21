from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to the Freelance Invoice API"


def test_create_client():
    response = client.post(
        "/clients",
        json={
            "name": "Test Client",
            "email": "test@gmail.com",
            "company": "Test Company"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Client created successfully."
    assert data["client"]["name"] == "Test Client"
    assert data["client"]["email"] == "test@gmail.com"
    assert data["client"]["company"] == "Test Company"


def test_get_client():
    response = client.get("/clients")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_missing_clients():
    response = client.get("/clients/9999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Client not found"



