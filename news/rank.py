from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
KINDS = ["today", "week", "month", "year"]
MONTHS = ["01 Jan", "02 Feb", "03 Mar", "04 Apr", "05 May", "06 Jun",
          "07 Jul", "08 Aug", "09 Sep", "10 Oct", "11 Nov", "12 Dec"]
KW = {"india": 15, "cert-in": 15, "upi": 15, "rbi": 12, "ransomware": 12,
      "zero-day": 12, "actively exploited": 12, "breach": 10, "data leak": 10,
      "critical": 8, "phishing": 6, "scam": 6, "fraud": 6, "vulnerability": 5,
      "malware": 5, "botnet": 4, "attack": 4}

def parse(ts):
    try:
        d = datetime.fromisoformat(ts)
    except (TypeError, ValueError):
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)

def when(ts):
    p = parse(ts)
    return p.astimezone(IST).strftime("%d %b %Y") if p else ""

def score(it):
    t = (it.get("title") or "").lower()
    s = (it.get("summary") or "").lower()
    return (sum(w * 2 for k, w in KW.items() if k in t)
            + sum(w for k, w in KW.items() if k in s))

def start(kind, now=None):
    d = (now or datetime.now(IST)).astimezone(IST)
    d0 = d.replace(hour=0, minute=0, second=0, microsecond=0)
    if kind == "today":
        return d0
    if kind == "week":
        return d0 - timedelta(days=d0.weekday())  # Monday
    if kind == "month":
        return d0.replace(day=1)
    return d0.replace(month=1, day=1)

def window(items, kind, now=None):
    s = start(kind, now)
    out = []
    for i in items:
        p = parse(i.get("ts"))
        if p and p >= s:
            out.append(i)
    return sorted(out, key=lambda i: (score(i), i["ts"]), reverse=True)

def monthly(items, year):
    n = [0] * 12
    for i in items:
        p = parse(i.get("ts"))
        if p:
            p = p.astimezone(IST)
            if p.year == year:
                n[p.month - 1] += 1
    return n
