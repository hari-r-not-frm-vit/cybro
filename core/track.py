from core import db

def done(user, kind, ref, score=0):
    """True if newly recorded, False if duplicate. Guests: session only."""
    if user["guest"]:
        s = user.setdefault("done", {})
        new = (kind, ref) not in s
        s.setdefault((kind, ref), score)
        return new
    return db.save_progress(user["id"], kind, ref, score)

def records(user):
    if user["guest"]:
        return [{"kind": k, "ref": r, "score": s, "created": ""}
                for (k, r), s in user.get("done", {}).items()]
    return db.get_progress(user["id"])

def refs(user, kind):
    return {r["ref"] for r in records(user) if r["kind"] == kind}
