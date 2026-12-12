from frontend.translate import t
import streamlit as st
from core import content, track

u = st.session_state.user
qs = content.load("quiz.json")
st.header(t("🧠 Quiz"))

with st.form("quiz"):
    picks = [st.radio(q["q"], q["options"], index=None, key=f"q{i}")
             for i, q in enumerate(qs)]
    go = st.form_submit_button("Submit")

if go:
    if None in picks:
        st.warning(t("Answer every question."))
    else:
        idx = [q["options"].index(p) for q, p in zip(qs, picks)]
        n = content.grade(qs, idx)
        pct = round(100 * n / len(qs))
        st.metric("Score", f"{n}/{len(qs)}", f"{pct}%", delta_color="off")
        for q, i in zip(qs, idx):
            st.write(("✅ " if i == q["answer"] else "❌ ") + q["q"])
            st.caption(q["why"])
        if track.done(u, "quiz", "main", pct):
            st.success(t("First score saved."))
