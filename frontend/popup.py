import streamlit as st
from core import daily, track

@st.dialog("🎯 Daily Challenge")
def daily_dialog():
    u = st.session_state.user
    d = daily.today()
    ch = daily.challenge(d)
    r = daily.ref(d)
    st.caption(f"{d.strftime('%d %b %Y')} (IST). Resets at midnight.")
    if not ch:
        st.warning("No challenges available.")
        return
    if r in track.refs(u, "daily"):
        st.success("Done for today. Come back tomorrow.")
        return
    with st.form("daily_popup"):
        pick = st.radio(ch["q"], ch["options"], index=None)
        go = st.form_submit_button("Submit", type="primary")
    if go and pick is None:
        st.warning("Choose an answer.")
    elif go:
        ok = daily.grade(ch, ch["options"].index(pick))
        if track.done(u, "daily", r, int(ok)):
            (st.success if ok else st.error)(
                "Correct! +20 XP" if ok else "Not quite. No XP today.")
        st.write(ch["why"])
