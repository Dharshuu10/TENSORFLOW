import redis
import hashlib
import json
from config import settings

r = redis.from_url(settings.REDIS_URL)

def make_cache_key(payload: dict):
    raw = json.dumps(payload, sort_keys=True)
    return hashlib.sha256(raw.encode()).hexdigest()

def get_cache(key):
    value = r.get(key)
    return value.decode() if value else None

def set_cache(key, value, ttl=300):
    r.setex(key, ttl, value)