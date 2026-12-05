import streamlit as st
from news import feed
from frontend.components import card

@st.cache_data(ttl=900)
def load():
    return feed.get_items()

st.header("🚨 Recent Incidents")
items = load()
sel = st.session_state.get("news_sel")

if sel is not None and sel < len(items):
    it = items[sel]
    if st.button("← Back to incidents"):
        st.session_state.news_sel = None
        st.rerun()
    st.subheader(it["title"])
    st.caption(f"{it['source']} · {it['date']}")
    st.write(it["summary"] or "No summary provided by the source.")
    st.link_button("Read full article at source ↗", it["link"])
    st.caption("Content is from a third-party feed. CYBRO does not verify it.")
elif not items:
    st.warning("News sources unavailable right now. Try again later.")
else:
    for i, it in enumerate(items):
        card(it["title"], it["source"], it["date"], it["summary"][:160] + "…")
        if st.button("Read", key=f"r{i}"):
            st.session_state.news_sel = i
            st.rerun()
