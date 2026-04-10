from src.core.app import create_app
from src.routers.health import router as health_router
from src.routers.version import router as version_router

app = create_app()

app.include_router(health_router)
app.include_router(version_router) 