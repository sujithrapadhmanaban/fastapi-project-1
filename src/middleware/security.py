from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, HTTPException
from src.core.redis import redis_client
import time


# 🔐 Request Size Limit Middleware
class RequestSizeLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        max_size = 1024 * 1024  # 1MB

        if request.headers.get("content-length"):
            if int(request.headers["content-length"]) > max_size:
                raise HTTPException(
                    status_code=413,
                    detail="Request too large"
                )

        return await call_next(request)


# 🔐 Security Headers Middleware
class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)

        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Content-Security-Policy"] = "default-src 'self'"

        return response


# 🚦 Rate Limiter (Redis-based)
RATE_LIMIT = 5          # max requests
WINDOW_SIZE = 60        # seconds


async def rate_limiter(request: Request):
    ip = request.client.host
    key = f"rate_limit:{ip}"

    try:
        current = redis_client.get(key)

        if current and int(current) >= RATE_LIMIT:
            raise HTTPException(
                status_code=429,
                detail="Too many requests, slow down"
            )

        redis_client.incr(key)

        if not current:
            redis_client.expire(key, WINDOW_SIZE)

    except HTTPException:
        raise

    except Exception as e:
        print(f"⚠️ Rate limiter error: {e}")