import streamlit as st
from core import content

NAMES = {"Beginner": "beginner", "Advanced": "advanced",
         "Safe browsing": "safe_browsing", "Password security": "passwords",
         "Social engineering": "social_eng", "Account protection": "account_protect",
         "Basic incident response": "incident"}
st.header("📚 Guides")
st.markdown(content.guide(NAMES[st.selectbox("Guide", list(NAMES))]))
