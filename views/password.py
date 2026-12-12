from frontend.translate import t
import streamlit as st
from core import password

st.header(t("🔑 Password Checker"))
st.caption("Checked in your session only. Nothing is saved, logged or sent.")
pw = st.text_input("Password", type="password", max_chars=128)
r = password.check(pw)
if r:
    st.progress((r["score"] + 1) / 5)
    st.subheader(r["label"])
    for t in r["tips"]:
        st.write("• " + t)
    st.info(t("A score is an estimate, not a guarantee. Don't type your real passwords on sites you don't trust."))
