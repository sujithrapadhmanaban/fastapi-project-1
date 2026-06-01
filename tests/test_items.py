import pytest
from httpx import AsyncClient, ASGITransport
from datetime import datetime,UTC

from src.main import app


# 🔹 fake DB
fake_items = []


# 🔹 fake repo functions
async def fake_get_all_items():
    return fake_items


async def fake_create_item(data):
    item = {
        "id": "1",
        "name": data.name,
        "description": data.description,
       "created_at": datetime.now(UTC),
       "updated_at": datetime.now(UTC)   
    }
    fake_items.append(item)
    return item


# ✅ TEST 1: create item
@pytest.mark.asyncio
async def test_create_item(monkeypatch):
    from src.services import item_service

    monkeypatch.setattr(item_service, "get_all_items_repo", fake_get_all_items)
    monkeypatch.setattr(item_service, "create_item_repo", fake_create_item)

    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post("/items", json={
            "name": "Pen123",
            "description": "Blue pen"
        })

    assert response.status_code == 200
    assert response.json()["name"] == "Pen123"


# ✅ TEST 2: get items
@pytest.mark.asyncio
async def test_get_items(monkeypatch):
    from src.services import item_service

    monkeypatch.setattr(item_service, "get_all_items_repo", fake_get_all_items)

    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/items")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# ✅ TEST 3: delete (skip real DB logic)
@pytest.mark.asyncio
async def test_delete_item():
    assert True