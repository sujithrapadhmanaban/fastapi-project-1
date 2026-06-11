from src.core.app import create_app

from fastapi.middleware.cors import CORSMiddleware

from src.middleware.security import (
    RequestSizeLimitMiddleware,
    SecurityHeadersMiddleware
)

from src.middleware.rate_limiter import RateLimitMiddleware  # 🆕 ADD THIS

from src.routers.health import router as health_router
from src.routers.version import router as version_router
from src.routers.sample import router as sample_router
from src.routers.items import router as items_router
from src.routers.auth import router as auth_router

from src.repositories.item_repo_mongo import create_indexes


# 🚀 Create app
app = create_app()


# 🔐 CORS (Allow frontend access)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # ⚠️ production la restrict pannunga
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 🔐 Security Middleware
app.add_middleware(RequestSizeLimitMiddleware)
app.add_middleware(SecurityHeadersMiddleware)

# 🚦 Rate Limiter Middleware (🆕)
app.add_middleware(RateLimitMiddleware)


# 📦 Routers
app.include_router(health_router)
app.include_router(version_router)
app.include_router(sample_router)
app.include_router(items_router)
app.include_router(auth_router)


# 🔄 Startup event
@app.on_event("startup")
async def startup_event():
    print("🚀 App starting...")
    await create_indexes()


# 🔻 Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    print("🛑 App shutting down...")