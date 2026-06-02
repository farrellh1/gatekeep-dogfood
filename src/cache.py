def get_cache():
    """In-memory cache for session lookups."""
    return {}


def put_cache(store, key, value):
    store[key] = value
    return store
