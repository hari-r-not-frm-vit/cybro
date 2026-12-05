from pathlib import Path
import streamlit as st
from frontend import rain

def inject():
    css = (Path(__file__).parent / "style.css").read_text()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    st.markdown(rain.html(), unsafe_allow_html=True)
