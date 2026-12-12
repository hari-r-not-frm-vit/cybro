from frontend.translate import t
from datetime import datetime
import pandas as pd
import streamlit as st
from news import service, rank
from frontend.components import card

@st.cache_data(ttl=900)
def load():
    return service.refresh()

items = load()
sel = {i["link"]: i for i in items}.get(st.session_state.get("news_sel"))
st.header(t("🚨 Incidents"))

if sel:
    if st.button("← Back"):
        st.session_state.news_sel = None
        st.rerun()
    st.subheader(sel["title"])
    st.caption(f"{sel['source']} · {rank.when(sel['ts'])}")
    st.write(sel["summary"] or "No summary provided by the source.")
    st.link_button("Read full article at source ↗", sel["link"])
    st.caption("Third-party content. CYBRO does not verify it.")
    st.stop()

if not items:
    st.warning(t("No news yet: sources unavailable and nothing stored."))
    st.stop()

year = datetime.now(rank.IST).year
df = pd.DataFrame({"Incidents": rank.monthly(items, year)}, index=rank.MONTHS)
st.subheader(f"Incidents per month, {year}")
st.bar_chart(df, x_label=t("Month"), y_label=t("Incidents (news items)"), color="#c0183a")
st.caption("Counts news items CYBRO has collected. Feeds only give recent items, "
           "so earlier months fill in over time. Top stories are ranked by keyword relevance.")

LABEL = {"today": "Today", "week": "This week", "month": "This month", "year": "This year"}
wins = {k: rank.window(items, k) for k in rank.KINDS}
tabs = st.tabs([f"{LABEL[k]} ({len(wins[k])})" for k in rank.KINDS])
for tab, k in zip(tabs, rank.KINDS):
    with tab:
        if not wins[k]:
            st.caption("No incidents in this period yet.")
        for n, it in enumerate(wins[k][:25]):
            card(it["title"], it["source"], rank.when(it["ts"]),
                 it["summary"][:160] + "…",
                 tag="TOP STORY" if n == 0 else "INCIDENT")
            if st.button("Read", key=f"{k}_{n}"):
                st.session_state.news_sel = it["link"]
                st.rerun()
