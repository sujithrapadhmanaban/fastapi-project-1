import json
from src.core.redis import redis_client

# 🔥 Default TTL (seconds)
DEFAULT_TTL = 120   # ✅ updated (2 minutes)


# ✅ Get cache
def get_cache(key: str):
    try:
        data = redis_client.get(key)

        if data:
            print(f"✅ Cache HIT: {key}")
            return json.loads(data)

        print(f"❌ Cache MISS: {key}")
        return None

    except Exception as e:
        print(f"⚠️ Cache ERROR (GET): {e}")
        return None


# ✅ Set cache
def set_cache(key: str, value, ttl=DEFAULT_TTL):
    try:
        redis_client.setex(
            key,
            ttl,
            json.dumps(value, default=str)   # 🔥 datetime fix
        )
        print(f"💾 Cache SET: {key}")

    except Exception as e:
        print(f"⚠️ Cache ERROR (SET): {e}")


# ✅ Delete cache
def delete_cache(key: str):
    try:
        redis_client.delete(key)
        print(f"🗑️ Cache DELETE: {key}")

    except Exception as e:
        print(f"⚠️ Cache ERROR (DELETE): {e}")