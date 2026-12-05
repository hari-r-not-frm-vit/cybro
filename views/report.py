import streamlit as st
from core import content

d = content.load("reporting.json")
st.header("📣 Report a Cybercrime")
if not d:
    st.warning("Reporting data missing.")
    st.stop()
st.error(f"Lost money? Call {d['helpline']} right now.")
st.subheader("What to do")
for i, s in enumerate(d["steps"], 1):
    st.write(f"{i}. {s}")
st.subheader("Official channels")
for l in d["links"]:
    st.link_button(l["name"], l["url"])
    st.caption(l["use"])
