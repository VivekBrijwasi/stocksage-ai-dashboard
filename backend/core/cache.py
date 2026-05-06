import redis

# ---------------- REDIS CLIENT ----------------
try:
    redis_client = redis.Redis(
        host="localhost",
        port=6379,
        db=0,
        decode_responses=True
    )
    redis_client.ping()
    print("✅ Redis connected")

except Exception as e:
    redis_client = None
    print("❌ Redis not connected:", e)


# ---------------- CACHE FUNCTIONS ----------------
def get_cache(key: str):
    if redis_client:
        return redis_client.get(key)
    return None


def set_cache(key: str, value: str, expire: int = 60):  # ✅ FIXED NAME
    if redis_client:
        redis_client.setex(key, expire, value)