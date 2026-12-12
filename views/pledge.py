from frontend.translate import t
import streamlit as st
from core import track

u = st.session_state.user
st.header(t("✍️ Cyber Security Pledge"))
if "pledge" in track.refs(u, "pledge"):
    st.success(t("You took the pledge. Thank you for staying safe."))
    st.stop()
PL = ["I will never share my OTP, PIN, CVV or password with anyone.",
      "I will pause and verify before clicking links or installing apps.",
      "I will use strong, unique passwords and two-step verification.",
      "I will report cyber fraud quickly: call 1930 and file at cybercrime.gov.in.",
      "I will help family and friends stay safe online."]
ticks = [st.checkbox(p, key=f"pl{i}") for i, p in enumerate(PL)]
if st.button("Take the pledge (+10 XP)", type="primary", disabled=not all(ticks)):
    track.done(u, "pledge", "pledge", 1)
    st.rerun()
