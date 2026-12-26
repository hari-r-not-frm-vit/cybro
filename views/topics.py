import streamlit as st
from core import topics, track
from frontend.icons import svg

u = st.session_state.user
ts = topics.all_topics()
read = track.refs(u, "topic")

st.header("📖 Awareness Topics A-Z")
st.caption("Short lessons in CYBRO's own words. Fictional or generic examples only.")
if not ts:
    st.warning("No topics found.")
    st.stop()

c1, c2 = st.columns([2, 1])
q = c1.text_input("Search", max_chars=100, placeholder="e.g. UPI, job, password")
cat = c2.selectbox("Category", [""] + topics.cats(ts), format_func=lambda x: x or "All")
res = topics.search(ts, q, cat)
st.caption(f"{len(res)} topic(s) | read {len(read)}/{len(ts)}")

for t in res:
    with st.expander(("✅ " if t["id"] in read else "") + t["title"]):
        st.markdown(
            f'<div style="width:56px;height:56px;color:#00ff41">{svg(t["id"], t["cat"])}</div>',
            unsafe_allow_html=True,
        )
        st.caption(t["cat"])
        st.write(f"**What it is:** {t['what']}")
        st.write(f"**Warning signs:** {t['signs']}")
        st.write(f"**What to do:** {t['do']}")
        if t["id"] not in read and st.button("Mark as read (+2 XP)", key="r_" + t["id"]):
            track.done(u, "topic", t["id"], 1)
            st.rerun()
