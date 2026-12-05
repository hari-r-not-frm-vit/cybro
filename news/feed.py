import html, re
from datetime import timezone
from email.utils import parsedate_to_datetime
from urllib.request import Request, urlopen
from defusedxml import ElementTree as ET

FEEDS = [
    ("The Hacker News", "https://feeds.feedburner.com/TheHackersNews"),
    ("BleepingComputer", "https://www.bleepingcomputer.com/feed/"),
    ("Google News: India cyber fraud",
     "https://news.google.com/rss/search?q=cyber+fraud+India+when:30d&hl=en-IN&gl=IN&ceid=IN:en"),
    ("Google News: UPI scam",
     "https://news.google.com/rss/search?q=UPI+scam+OR+digital+arrest+when:30d&hl=en-IN&gl=IN&ceid=IN:en"),
]
MAX_BYTES = 2_000_000

def _clean(s, n=400):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()[:n]

def _fetch(src, url):
    req = Request(url, headers={"User-Agent": "CYBRO/1.0"})
    with urlopen(req, timeout=6) as r:
        root = ET.fromstring(r.read(MAX_BYTES))
    out = []
    for it in root.iter("item"):
        link = (it.findtext("link") or "").strip()
        if not link.startswith(("http://", "https://")):
            continue
        try:
            dt = parsedate_to_datetime(it.findtext("pubDate"))
        except Exception:
            dt = None
        out.append({"title": _clean(it.findtext("title"), 200), "link": link,
                    "summary": _clean(it.findtext("description")),
                    "source": src, "dt": dt,
                    "date": dt.strftime("%d %b %Y") if dt else ""})
    return out

def get_items(limit=30):
    items = []
    for src, url in FEEDS:
        try:
            items += _fetch(src, url)
        except Exception:
            continue  # source down: skip
    items.sort(key=lambda x: x["dt"].timestamp() if x["dt"] else 0, reverse=True)
    for i in items:
        dt = i.pop("dt")
        if dt is not None and dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        i["ts"] = dt.astimezone(timezone.utc).isoformat() if dt else ""
    return items[:limit]
