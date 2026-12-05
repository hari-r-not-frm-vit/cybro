from datetime import datetime, timedelta, timezone
from core import content

IST = timezone(timedelta(hours=5, minutes=30))  # fixed offset, no DST in India

def today(now=None):
    return (now or datetime.now(IST)).astimezone(IST).date()

def challenge(d):
    qs = content.load("challenges.json")
    return qs[d.toordinal() % len(qs)] if qs else None

def ref(d):
    return d.isoformat()

def grade(ch, pick):
    return pick == ch["answer"]
