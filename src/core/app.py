from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.core.config import settings
from src.core.logging import setup_logging
from src.repositories.item_repo_mongo import create_indexes


# ✅ lifespan handler (NEW WAY)
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 App starting...")

    # 👉 startup logic
    await create_indexes()

    yield

    print("🛑 App shutting down...")
    # 👉 shutdown logic (if needed)


def create_app():
    setup_logging()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan   # ✅ IMPORTANT LINE
    )

    return app