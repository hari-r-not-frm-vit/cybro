from frontend.translate import t
import streamlit as st
from core import daily, track

u = st.session_state.user
d = daily.today()
ch = daily.challenge(d)
r = daily.ref(d)
st.header(t("📅 Daily Challenge"))
st.caption(f"Date (IST): {d.strftime('%d %b %Y')}. Resets at midnight IST.")

if not ch:
    st.warning(t("No challenges available."))
elif r in track.refs(u, "daily"):
    st.success(t("Done for today. Come back tomorrow."))
else:
    with st.form("daily"):
        pick = st.radio(ch["q"], ch["options"], index=None)
        go = st.form_submit_button("Submit")
    if go and pick is None:
        st.warning(t("Choose an answer."))
    elif go:
        ok = daily.grade(ch, ch["options"].index(pick))
        if track.done(u, "daily", r, int(ok)):
            (st.success if ok else st.error)("Correct! +20 XP" if ok else "Not quite. No XP today.")
        st.write(ch["why"])
