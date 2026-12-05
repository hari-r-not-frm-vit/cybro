import json
from datetime import date
from pathlib import Path
import streamlit as st
from core import db
from news import feed
from frontend.components import hero, card

D = Path(__file__).resolve().parent.parent / "data"

def load(name):
    try:
        return json.loads((D / name).read_text(encoding="utf-8"))
    except Exception:
        return []

@st.cache_data(ttl=900)
def top_news():
    return feed.get_items(3)

u = st.session_state.user
hero("Welcome to CYBRO", f"Stay safe online, {u['name']}. Learn. Scan. Report.")

if u["guest"]:
    st.info("Guest mode: progress is not stored.")
else:
    st.metric("Items completed", len(db.get_progress(u["id"])))

tips = load("tips.json")
if tips:
    st.subheader("💡 Tip of the day")
    st.write(tips[date.today().toordinal() % len(tips)])

st.subheader("📊 Statistics")
stats = [s for s in load("stats.json")
         if isinstance(s,dict) and s.get("verified") and str(s.get("url", "")).startswith("https://")]
if not stats:
    st.caption("No verified statistics added yet.")
for s in stats:
    st.write(f"{s['figure']}  \n*Source: [{s['source']}]({s['url']}), {s['date']}*")

st.subheader("🚨 Latest incidents")
news = top_news()
if not news:
    st.caption("News sources unavailable right now.")
for n in news:
    card(n["title"], n["source"], n["date"], n["summary"][:140] + "…")
