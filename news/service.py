from news import feed, store

def refresh():
    """Fetch, save, return everything stored. Works offline from stored history."""
    try:
        store.save(feed.get_items(100))
    except Exception:
        pass
    return store.load()
