import html
from core import content, daily

PASS = 70

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><title>CYBRO Certificate</title>
<style>body{background:#141417;margin:0;font-family:Georgia,serif;color:#ece8f0}
.c{max-width:760px;margin:40px auto;padding:48px;border:4px double #d4af37;background:#1f1d24;text-align:center}
h1{color:#d4af37;letter-spacing:4px}.n{font-size:2rem;color:#c0183a;margin:24px 0}
.p{color:#8e7a9c}</style></head><body><div class="c">
<h1>CYBRO</h1><p class="p">Certificate of Cybersecurity Awareness</p>
<p>This certifies that</p><div class="n">@@NAME@@</div>
<p>completed the CYBRO awareness programme: quiz, phishing inbox and daily challenge.</p>
<p class="p">Completed on @@DATE@@</p></div></body></html>"""

def check(records):
    """Return (eligible, list_of_missing)."""
    miss = []
    best = max([r["score"] for r in records if r["kind"] == "quiz"], default=-1)
    if best < PASS:
        miss.append(f"Quiz: score {PASS}%+ (best so far: {max(best, 0)}%)")
    ids = {e["id"] for e in content.load("inbox.json")}
    seen = {r["ref"] for r in records if r["kind"] == "inbox"}
    if not ids or not ids <= seen:
        miss.append(f"Inbox: attempt every email ({len(ids & seen)}/{len(ids)})")
    if not any(r["kind"] == "daily" for r in records):
        miss.append("Complete at least 1 daily challenge")
    return (not miss), miss

def build(name, records):
    ok, miss = check(records)
    if not ok:
        raise ValueError("; ".join(miss))
    dates = [r["created"][:10] for r in records if r.get("created")]
    d = max(dates) if dates else daily.today().isoformat()
    return (TEMPLATE.replace("@@NAME@@", html.escape(str(name)))
            .replace("@@DATE@@", html.escape(d)))
