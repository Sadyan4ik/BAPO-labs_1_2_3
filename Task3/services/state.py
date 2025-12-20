import os
import redis

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

KEY = "api_type"

def get_type(default: str):
    return r.get(KEY) or default

def set_type(value: str):
    r.set(KEY, value)
