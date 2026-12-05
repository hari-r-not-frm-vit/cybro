import html
import streamlit as st

def esc(s):
    return html.escape(str(s or ""))

def _h(s):
    st.markdown(s, unsafe_allow_html=True)

def hero(title, sub, badge=""):
    b = f'<span class="hx-badge">{esc(badge)}</span><br>' if badge else ""
    _h(f'<div class="hx">{b}<div class="hx-title">{esc(title)}</div>'
       f'<p class="hx-sub">{esc(sub)}</p></div>')

def section(title, sub=""):
    s = f"<span>{esc(sub)}</span>" if sub else ""
    _h(f'<div class="sec"><h3>{esc(title)}</h3>{s}</div>')

def stats(tiles):
    t = "".join(f'<div class="stt"><b>{esc(v)}</b><small>{esc(l)}</small></div>'
                for v, l in tiles)
    _h(f'<div class="stg">{t}</div>')

def feature(icon, title, desc):
    _h(f'<div class="ft"><div class="ft-i">{esc(icon)}</div>'
       f'<h4>{esc(title)}</h4><p>{esc(desc)}</p></div>')

def ticker(titles):
    if not titles:
        return
    t = " &nbsp;✦&nbsp; ".join(esc(x) for x in titles)
    _h(f'<div class="tk"><div>🔴 LIVE &nbsp; {t}</div></div>')

def card(title, source="", date="", snippet="", tag="INCIDENT"):
    top = " cy-top" if tag == "TOP STORY" else ""
    _h(f'<div class="cy-card{top}"><span class="cy-tag">{esc(tag)}</span>'
       f'<span class="cy-meta">{esc(source)} · {esc(date)}</span>'
       f'<h4>{esc(title)}</h4><div>{esc(snippet)}</div></div>')
