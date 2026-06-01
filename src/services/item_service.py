from src.repositories.item_repo_mongo import (
    create_item_repo,
    get_all_items_repo,
    get_item_by_id_repo,
    update_item_repo,
    delete_item_repo
)

from src.core.errors import (
    NotFoundException,
    ConflictException
)


# ✅ CREATE
async def create_item_service(data):

    # 🔹 Duplicate check மட்டும்
    items = await get_all_items_repo()
    for item in items:
        if item["name"].lower() == data.name.lower():
            raise ConflictException("Item already exists")

    return await create_item_repo(data)


# ✅ GET ALL
async def get_all_items_service():
    return await get_all_items_repo()


# ✅ GET BY ID
async def get_item_by_id_service(item_id: str):
    item = await get_item_by_id_repo(item_id)

    if not item:
        raise NotFoundException("Item not found")

    return item


# ✏ UPDATE
async def update_item_service(item_id: str, data):

    existing_item = await get_item_by_id_repo(item_id)
    if not existing_item:
        raise NotFoundException("Item not found")

    # 🔹 Duplicate check (exclude same item)
    items = await get_all_items_repo()
    for item in items:
        if item["name"].lower() == data.name.lower() and item["id"] != item_id:
            raise ConflictException("Item already exists")

    return await update_item_repo(item_id, data)


# ❌ DELETE
async def delete_item_service(item_id: str):
    success = await delete_item_repo(item_id)

    if not success:
        raise NotFoundException("Item not found")

    return {"message": "Item deleted successfully"}