from src.core.db import db
from bson import ObjectId
from datetime import datetime

collection = db["items"]


def serialize_item(item):
    item["id"] = str(item["_id"])
    del item["_id"]
    return item


async def create_item_repo(data):
    item = {
        "name": data.name,
        "description": data.description,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }

    result = await collection.insert_one(item)

    item["id"] = str(result.inserted_id)
    return item


async def get_item_by_id_repo(item_id: str):
    item = await collection.find_one({"_id": ObjectId(item_id)})

    if item:
        return serialize_item(item)

    return None


async def get_all_items_repo():
    items = []

    async for item in collection.find():
        items.append(serialize_item(item))

    return items


async def update_item_repo(item_id: str, data):
    await collection.update_one(
        {"_id": ObjectId(item_id)},
        {
            "$set": {
                "name": data.name,
                "description": data.description,
                "updated_at": datetime.utcnow()
            }
        }
    )

    return await get_item_by_id_repo(item_id)


async def delete_item_repo(item_id: str):
    result = await collection.delete_one({"_id": ObjectId(item_id)})
    return result.deleted_count > 0


async def create_indexes():
    await collection.create_index("name", unique=True)