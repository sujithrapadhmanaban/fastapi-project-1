from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, HTTPException
import time

from src.core.redis import redis_client


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        client_ip = request.client.host
        key = f"rate_limit:{client_ip}"

        limit = 5   # max requests
        window = 60  # seconds

        try:
            current = redis_client.get(key)

            if current:
                current = int(current)

                if current >= limit:
                    raise HTTPException(
                        status_code=429,
                        detail="Too many requests"
                    )

                redis_client.incr(key)

            else:
                redis_client.setex(key, window, 1)

        except Exception as e:
            print(f"⚠️ Rate limiter error: {e}")

        return await call_next(request)