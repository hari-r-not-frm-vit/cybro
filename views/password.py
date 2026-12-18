import streamlit as st
from frontend.translate import t
from core import password

st.header(t("🔑 Password Checker"))
st.caption(t("Checked in your session only. Nothing is saved, logged or sent."))

pw = st.text_input(t("Password"), type="password", max_chars=128)

if pw:
    r = password.check(pw)
    if r:
        st.progress((r["score"] + 1) / 5)
        st.subheader(t(r["label"]) if r["label"] else r["label"])

        # Renamed loop variable from 't' to 'tip' so it doesn't shadow translate()
        for tip in r["tips"]:
            st.write("• " + t(tip))

        st.info(
            t("A score is an estimate, not a guarantee. Don't type your real passwords on sites you don't trust.")
        )
