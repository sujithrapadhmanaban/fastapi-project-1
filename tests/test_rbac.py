import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


# 🔧 helper function - create user & login
def create_user_and_login(email, password):
    client.post("/auth/register", json={
        "email": email,
        "password": password
    })

    res = client.post(
        "/auth/login",
        data={
            "username": email,
            "password": password
        }
    )

    return res.json()["access_token"]


# ❌ Normal user should NOT access admin route
def test_user_cannot_access_admin():
    token = create_user_and_login("user@gmail.com", "1234")

    res = client.get(
        "/auth/admin-only",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code == 403


# ✅ Admin CAN access admin route
def test_admin_can_access():
    # register admin (⚠️ make sure role = admin in code)
    token = create_user_and_login("admin@gmail.com", "1234")

    res = client.get(
        "/auth/admin-only",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code == 200


# ✅ Admin can get users list
def test_admin_get_users():
    token = create_user_and_login("admin2@gmail.com", "1234")

    res = client.get(
        "/auth/users",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code == 200
    assert isinstance(res.json(), list)


# ✅ Pagination test
def test_users_pagination():
    token = create_user_and_login("admin3@gmail.com", "1234")

    res = client.get(
        "/auth/users?skip=0&limit=1",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code == 200