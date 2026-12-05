import json
from datetime import date
from pathlib import Path
import streamlit as st
from core import daily, track, xp
from news import service, rank
from frontend.components import hero, card
from frontend.popup import daily_dialog

D = Path(__file__).resolve().parent.parent / "data"

def load(name):
    try:
        return json.loads((D / name).read_text(encoding="utf-8"))
    except Exception:
        return []

@st.cache_data(ttl=900)
def news_items():
    return service.refresh()

u = st.session_state.user
hero("Welcome to CYBRO", f"Stay safe online, {u['name']}. Learn. Scan. Report.")

recs = track.records(u)
x = xp.total(recs)
lv = xp.level(x)
c1, c2, c3 = st.columns(3)
c1.metric("Level", lv["level"])
c2.metric("XP", x)
c3.metric("Activities", len(recs))
st.progress(lv["pct"])
if u["guest"]:
    st.info("Guest mode: progress is lost when the tab closes.")

done_today = daily.ref(daily.today()) in track.refs(u, "daily")
if not st.session_state.get("daily_seen"):
    st.session_state.daily_seen = True
    if not done_today:
        daily_dialog()
if not done_today and st.button("🎯 Today's challenge", type="primary"):
    daily_dialog()

tips = load("tips.json")
if tips:
    st.subheader("💡 Tip of the day")
    st.write(tips[date.today().toordinal() % len(tips)])

st.subheader("🚨 Top incidents")
its = news_items()
top = rank.window(its, "week") or rank.window(its, "year")
if not top:
    st.caption("No news available yet.")
for n, it in enumerate(top[:3]):
    card(it["title"], it["source"], rank.when(it["ts"]), it["summary"][:140] + "…",
         tag="TOP STORY" if n == 0 else "INCIDENT")

stats = [s for s in load("stats.json")
         if isinstance(s, dict) and s.get("verified")
         and str(s.get("url", "")).startswith("https://")]
if stats:
    st.subheader("📊 Statistics")
    for s in stats:
        st.write(f"{s['figure']}  \n*Source: [{s['source']}]({s['url']}), {s['date']}*")
