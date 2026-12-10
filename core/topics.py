from core import content

def all_topics():
    keys = {"id", "cat", "title", "what", "signs", "do"}
    topics = []
    seen = set()

    # Order matters: load the master list first, then others
    for filename in ("topics_kn.json", "topics_3.json", "topics.json"):
        data = content.load(filename)
        if not isinstance(data, list):
            continue
        for topic in data:
            if not isinstance(topic, dict) or not keys <= topic.keys():
                continue
            topic_id = topic["id"]
            if topic_id in seen:
                continue
            seen.add(topic_id)
            topics.append(topic)

    return topics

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

def detail(tid):
    d = content.load("details.json")
    x = d.get(tid) if isinstance(d, dict) else None
    if not isinstance(x, dict) or not {"detail", "example", "check"} <= x.keys():
        return None
    c = x["check"]
    if (not isinstance(c, dict) or not {"q", "options", "answer", "why"} <= c.keys()
            or not isinstance(c["answer"], int)
            or not 0 <= c["answer"] < len(c["options"])):
        return None
    return x
