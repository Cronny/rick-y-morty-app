# cache.py
import time

_cache = {}
TTL = 300  # segundos (5 minutos)

def get(key):
    entry = _cache.get(key)
    if entry and (time.time() - entry["ts"]) < TTL:
        return entry["value"]
    return None

def set(key, value):
    _cache[key] = {"value": value, "ts": time.time()}