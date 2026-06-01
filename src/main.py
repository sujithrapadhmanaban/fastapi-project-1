from src.core.app import create_app
from src.routers.health import router as health_router
from src.routers.version import router as version_router
from src.routers.sample import router as sample_router
from src.routers.items import router as items_router
from src.routers.auth import router as auth_router

from src.repositories.item_repo_mongo import create_indexes

app = create_app()

app.include_router(health_router)
app.include_router(version_router) 
app.include_router(sample_router)
app.include_router(items_router) 
app.include_router(auth_router)

async def startup_event():
    await create_indexes()