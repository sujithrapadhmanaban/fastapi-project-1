from fastapi import APIRouter, HTTPException, Depends
from src.schemas.item import ItemCreate, ItemResponse

from src.services.item_service import (
    create_item_service,
    get_all_items_service,
    get_item_by_id_service,
    update_item_service,
    delete_item_service
)

from src.services.cache_service import (
    get_cache,
    set_cache,
    delete_cache
)

from src.middleware.security import rate_limiter  # 🚦 added

from src.core.errors import (
    AppException,
    NotFoundException,
    ConflictException,
    ValidationException
)

router = APIRouter()


# ✅ CREATE
@router.post("/items", response_model=ItemResponse)
async def create_item(data: ItemCreate):
    try:
        item = await create_item_service(data)

        # 🔥 cache invalidate
        delete_cache("items_list")

        return item

    except ValidationException as e:
        raise HTTPException(status_code=400, detail=e.message)

    except ConflictException as e:
        raise HTTPException(status_code=409, detail=e.message)

    except AppException as e:
        raise HTTPException(status_code=400, detail=e.message)


# ✅ GET ALL (🔥 CACHE + 🚦 RATE LIMIT)
@router.get("/items", dependencies=[Depends(rate_limiter)])
async def get_items():
    try:
        cache_key = "items_list"

        # 🔥 check cache
        cached = get_cache(cache_key)
        if cached:
            return cached

        # 🔥 service call
        items = await get_all_items_service()

        # 🔥 store cache
        set_cache(cache_key, items)

        return items

    except AppException as e:
        raise HTTPException(status_code=400, detail=e.message)


# ✅ GET BY ID (🔥 CACHE + 🚦 RATE LIMIT)
@router.get("/items/{item_id}", response_model=ItemResponse, dependencies=[Depends(rate_limiter)])
async def get_item(item_id: str):
    try:
        cache_key = f"item_{item_id}"

        cached = get_cache(cache_key)
        if cached:
            return cached

        item = await get_item_by_id_service(item_id)

        set_cache(cache_key, item)

        return item

    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


# ✏ UPDATE
@router.put("/items/{item_id}", response_model=ItemResponse)
async def update_item(item_id: str, data: ItemCreate):
    try:
        item = await update_item_service(item_id, data)

        # 🔥 invalidate cache
        delete_cache("items_list")
        delete_cache(f"item_{item_id}")

        return item

    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


# ❌ DELETE
@router.delete("/items/{item_id}")
async def delete_item(item_id: str):
    try:
        success = await delete_item_service(item_id)

        if not success:
            raise NotFoundException("Item not found")

        # 🔥 invalidate cache
        delete_cache("items_list")
        delete_cache(f"item_{item_id}")

        return {"message": "Item deleted successfully"}

    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)