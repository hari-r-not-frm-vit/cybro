from core import jagrookta
from core import jagrookta
import json
from datetime import date
from pathlib import Path
import streamlit as st
from frontend.translate import t
from core import daily, track, xp, badges
from news import service, rank
from frontend.components import hero, section, stats, feature, ticker, card
from frontend.popup import daily_dialog

D = Path(__file__).resolve().parent.parent / "data"

def load(name):
    try:
        return json.loads((D / name)).read_text(encoding="utf-8")
    except Exception:
        return []

@st.cache_data(ttl=900)
def news_items():
    return service.refresh()

FEATS = [
    ("scanner", t("Scam Scanner"), "Paste a suspicious message. Get a risk score and every red flag explained.", "views/scanner.py"),
    ("inbox", t("Inbox Simulator"), "Spot the phishing email. Practice on realistic fictional inboxes.", "views/inbox_sim.py"),
    ("password", t("Password Check"), "Test password strength locally. Nothing saved or sent.", "views/password.py"),
    ("shield", t("India Scam Shield"), "UPI, KYC, challan, digital arrest. Learn how each scam works.", "views/scam_shield.py"),
    ("quiz", "Quiz", "Test yourself and earn XP, levels and badges.", "views/quiz.py"),
    ("report", "Report Fraud", "Lost money? Exact steps and official channels. Call 1930.", "views/report.py"),
]

u = st.session_state.user
recs = track.records(u)
x = xp.total(recs)
lv = xp.level(x)
its = news_items()

hero("Outsmart every scam.", f"Welcome, {u['name']}. Learn, scan and report cyber fraud, built for India.",
     badge="☠ THINK LIKE AN ATTACKER. DEFEND LIKE A PRO.")
ticker([i["title"] for i in rank.window(its, "week")[:8]])
if jagrookta.is_day():
    st.success(t("📅 Cyber Jagrookta Diwas today! Share one safety tip with someone."))
else:
    st.caption(f"Next Cyber Jagrookta Diwas: {jagrookta.next_day().strftime('%d %b %Y')}")
if jagrookta.is_day():
    st.success(t("📅 Cyber Jagrookta Diwas today! Share one safety tip with someone."))
else:
    st.caption(f"Next Cyber Jagrookta Diwas: {jagrookta.next_day().strftime('%d %b %Y')}")

stats([(lv["level"], "Level"), (x, "XP"), (len(recs), "Activities"),
       (len(badges.earned(recs)), "Badges")])
st.progress(lv["pct"])
if u["guest"]:
    st.info(t("Guest mode: progress is lost when the tab closes."))

done_today = daily.ref(daily.today()) in track.refs(u, "daily")
if not st.session_state.get("daily_seen"):
    st.session_state.daily_seen = True
    if not done_today:
        daily_dialog()
if not done_today and st.button("🎯 Take today's challenge (+20 XP)", type="primary"):
    daily_dialog()

section(t("Your toolkit"), t("Pick a tool and start"))
for row in range(0, len(FEATS), 3):
    cols = st.columns(3)
    for col, (ic, t, d, pg) in zip(cols, FEATS[row:row + 3]):
        with col:
            feature(ic, t, d)
            st.page_link(pg, label=t("Open →"))

section("Top incidents", "Best stories first")
top = rank.window(its, "week") or rank.window(its, "year")
if not top:
    st.caption("No news available yet.")
for n, it in enumerate(top[:3]):
    card(it["title"], it["source"], rank.when(it["ts"]), it["summary"][:140] + "…",
         tag="TOP STORY" if n == 0 else "INCIDENT")

tips = load("tips.json")
if tips:
    section("Tip of the day")
    st.write(tips[date.today().toordinal() % len(tips)])

stt = [s for s in load("stats.json")
       if isinstance(s, dict) and s.get("verified")
       and str(s.get("url", "")).startswith("https://")]
if stt:
    section("Statistics")
    for s in stt:
        st.write(f"{s['figure']}  \n*Source: [{s['source']}]({s['url']}), {s['date']}*")
