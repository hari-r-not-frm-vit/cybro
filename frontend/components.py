import html
import streamlit as st

HAT = ('<svg class="hx-hat" viewBox="0 0 120 140" aria-hidden="true">'
       '<path d="M10 140 C14 108 36 98 60 98 C84 98 106 108 110 140Z" fill="#030604" stroke="#00ff41" stroke-width="2"/>'
       '<ellipse cx="60" cy="82" rx="22" ry="17" fill="#000" stroke="#00ff41" stroke-width="1.5"/>'
       '<circle cx="51" cy="82" r="3.2" fill="#00ff41"/><circle cx="69" cy="82" r="3.2" fill="#00ff41"/>'
       '<ellipse cx="60" cy="62" rx="54" ry="12" fill="#030604" stroke="#00ff41" stroke-width="2"/>'
       '<path d="M30 60 C30 22 42 8 60 8 C78 8 90 22 90 60Z" fill="#030604" stroke="#00ff41" stroke-width="2"/>'
       '<rect x="31" y="44" width="58" height="9" fill="#00ff41" opacity=".85"/></svg>')

def esc(s):
    return html.escape(str(s or ""))

def _h(s):
    st.markdown(s, unsafe_allow_html=True)

def hero(title, sub, badge=""):
    b = f'<span class="hx-badge">{esc(badge)}</span><br>' if badge else ""
    _h(f'<div class="hx">{HAT}{b}<div class="hx-pr">root@cybro:~# ./stop_scams --now</div>'
       f'<div class="hx-title">{esc(title)}</div><p class="hx-sub">{esc(sub)}</p></div>')

def section(title, sub=""):
    s = f"<span>{esc(sub)}</span>" if sub else ""
    _h(f'<div class="sec"><h3>&gt; {esc(title)}</h3>{s}</div>')

def stats(tiles):
    t = "".join(f'<div class="stt"><b>{esc(v)}</b><small>{esc(l)}</small></div>'
                for v, l in tiles)
    _h(f'<div class="stg">{t}</div>')

def feature(icon, title, desc):
    from frontend.icons import icon as _ic
    ic = _ic(icon, 30) if icon.isascii() else esc(icon)
    _h(f'<div class="ft"><div class="ft-i">{ic}</div>'
       f'<h4>{esc(title)}</h4><p>{esc(desc)}</p></div>')

def ticker(titles):
    if not titles:
        return
    t = " &nbsp;//&nbsp; ".join(esc(x) for x in titles)
    _h(f'<div class="tk"><div>[LIVE] &nbsp; {t}</div></div>')

def card(title, source="", date="", snippet="", tag="INCIDENT"):
    top = " cy-top" if tag == "TOP STORY" else ""
    _h(f'<div class="cy-card{top}"><span class="cy-tag">{esc(tag)}</span>'
       f'<span class="cy-meta">{esc(source)} · {esc(date)}</span>'
       f'<h4>{esc(title)}</h4><div>{esc(snippet)}</div></div>')
from frontend.hat import HAT  # new hat overrides the old one
