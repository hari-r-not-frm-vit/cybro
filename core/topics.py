from core import content

def all_topics():
    keys = {"id", "cat", "title", "what", "signs", "do"}
    return [t for t in content.load("topics.json")
            if isinstance(t, dict) and keys <= t.keys()]

def cats(ts):
    return sorted({t["cat"] for t in ts})

def search(ts, q="", cat=""):
    q = (q or "").strip().lower()[:100]
    out = []
    for t in ts:
        if cat and t["cat"] != cat:
            continue
        blob = " ".join([t["title"], t["what"], t["signs"], t["do"]]).lower()
        if q and q not in blob:
            continue
        out.append(t)
    return sorted(out, key=lambda t: t["title"].lower())
