from frontend.translate import t
import streamlit as st
from core import content

st.header(t("🛡️ India Scam Shield"))
st.caption("Educational lessons. Examples are generic, not real incidents.")
for s in content.load("scams.json"):
    with st.expander(s["title"]):
        st.write(f"**How it works:** {s['how']}")
        st.write(f"**Warning signs:** {s['signs']}")
        st.write(f"**What to do:** {s['do']}")
