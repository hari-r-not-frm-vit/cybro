from frontend.translate import t
import streamlit as st
from core import content

d = content.load("reporting.json")
st.header(t("📣 Report a Cybercrime"))
if not d:
    st.warning(t("Reporting data missing."))
    st.stop()
st.error(f"Lost money? Call {d['helpline']} right now.")
st.subheader(t("What to do"))
for i, s in enumerate(d["steps"], 1):
    st.write(f"{i}. {s}")
st.subheader(t("Official channels"))
for l in d["links"]:
    st.link_button(l["name"], l["url"])
    st.caption(l["use"])
