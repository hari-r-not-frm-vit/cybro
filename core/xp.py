LEVELS = [0, 50, 120, 220, 350, 500]

def xp_for(rec):
    k, s = rec["kind"], rec["score"]
    if k == "inbox":
        return 10 if s == 1 else 2
    if k == "quiz":
        return max(0, min(100, s)) // 2
    if k == "daily":
        return 20 if s == 1 else 0
    if k == "topic":
        return 2
    if k == "pledge":
        return 10
    if k == "topic":
        return 2
    if k == "pledge":
        return 10
    return 0

def total(records):
    return sum(xp_for(r) for r in records)

def level(xp):
    xp = max(0, xp)
    n = max(i for i, t in enumerate(LEVELS) if xp >= t)
    floor = LEVELS[n]
    nxt = LEVELS[n + 1] if n + 1 < len(LEVELS) else None
    pct = 1.0 if nxt is None else (xp - floor) / (nxt - floor)
    return {"level": n + 1, "floor": floor, "next": nxt, "pct": pct}
