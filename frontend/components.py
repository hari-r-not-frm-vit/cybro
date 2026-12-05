import html
import streamlit as st

def esc(s):
    return html.escape(str(s or ""))

def hero(title, sub):
    st.markdown(
        f'<div class="cy-hero"><h2>{esc(title)}</h2><p>{esc(sub)}</p></div>',
        unsafe_allow_html=True)

def card(title, source="", date="", snippet="", tag="INCIDENT"):
    top = " cy-top" if tag == "TOP STORY" else ""
    st.markdown(
        f'<div class="cy-card{top}"><span class="cy-tag">{esc(tag)}</span>'
        f'<span class="cy-meta">{esc(source)} · {esc(date)}</span>'
        f'<h4>{esc(title)}</h4><div>{esc(snippet)}</div></div>',
        unsafe_allow_html=True)
