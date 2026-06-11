from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


# ✅ Test Register
def test_register():
    response = client.post("/auth/register", json={
        "email": "test1@gmail.com",
        "password": "test123"
    })

    assert response.status_code == 200
    assert response.json()["msg"] == "User registered"


# ✅ Test Login
def test_login():
    # register first
    client.post("/auth/register", json={
        "email": "test2@gmail.com",
        "password": "test123"
    })

    response = client.post("/auth/login", data={
        "username": "test2@gmail.com",
        "password": "test123"
    })

    assert response.status_code == 200
    assert "access_token" in response.json()


# ✅ Test Protected Route
def test_get_me():
    # register
    client.post("/auth/register", json={
        "email": "test3@gmail.com",
        "password": "test123"
    })

    # login
    login = client.post("/auth/login", data={
        "username": "test3@gmail.com",
        "password": "test123"
    })

    token = login.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "test3@gmail.com"


# ✅ Test Refresh Token
def test_refresh():
    # register
    client.post("/auth/register", json={
        "email": "test4@gmail.com",
        "password": "test123"
    })

    # login
    login = client.post("/auth/login", data={
        "username": "test4@gmail.com",
        "password": "test123"
    })

    refresh_token = login.json()["refresh_token"]

    response = client.post("/auth/refresh", json={
        "refresh_token": refresh_token
    })

    assert response.status_code == 200
    assert "access_token" in response.json()