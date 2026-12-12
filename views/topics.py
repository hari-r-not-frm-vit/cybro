from frontend.translate import t
import streamlit as st
from core import topics, track
from frontend.icons import svg

u = st.session_state.user
ts = topics.all_topics()
read = track.refs(u, "topic")
st.header(t("📖 ಜಾಗೃತಿ ವಿಷಯಗಳು A-Z"))
st.caption("CYBRO ಯ ಸ್ವಂತ ಪದಗಳಲ್ಲಿ ಸಣ್ಣ ಪಾಠಗಳು. ಕಾಲ್ಪನಿಕ ಉದಾಹರಣೆಗಳು ಮಾತ್ರ.")
if not ts:
    st.warning(t("No topics found."))
    st.stop()

c1, c2 = st.columns([2, 1])
q = c1.text_input("ಹುಡುಕಿ", max_chars=100, placeholder="ಉದಾ: UPI, ಕೆಲಸ, ಪಾಸ್ವರ್ಡ್")
cat = c2.selectbox("ವರ್ಗ", [""] + topics.cats(ts), format_func=lambda x: x or "ಎಲ್ಲಾ")
res = topics.search(ts, q, cat)
st.caption(f"{len(res)} topic(s) | read {len(read)}/{len(ts)}")
for t in res:
    with st.expander(("✅ " if t["id"] in read else "") + t["title"]):
        st.markdown(f'<div style="width:56px;height:56px;color:#00ff41">{svg(t["id"], t["cat"])}</div>', unsafe_allow_html=True)
        st.caption(t["cat"])
        st.write(f"**ಇದು ಏನು:** {t['what']}")
        st.write(f"**ಎಚ್ಚರಿಕೆಯ ಚಿಹ್ನೆಗಳು:** {t['signs']}")
        st.write(f"**ಏನು ಮಾಡಬೇಕು:** {t['do']}")
        if t["id"] not in read and st.button("ಓದಿದೆ ಎಂದು ಗುರುತಿಸಿ (+2 XP)", key="r_" + t["id"]):
            track.done(u, "topic", t["id"], 1)
            st.rerun()
