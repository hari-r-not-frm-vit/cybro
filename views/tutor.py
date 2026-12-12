from frontend.translate import t
import streamlit as st
from core import topics, tutor

st.header(t("🤖 AI Tutor"))
if not tutor.enabled():
    st.warning(t("AI tutor is off. The admin must set ANTHROPIC_API_KEY before starting CYBRO."))
    st.stop()
ts = topics.all_topics()
if not ts:
    st.stop()
t = st.selectbox("Topic", ts, format_func=lambda x: x["title"])
st.caption("Messages are sent to Anthropic. Never type OTPs, PINs, passwords or personal "
           "details. The AI can be wrong, so confirm with official sources. No XP is given for chat.")
hist = st.session_state.setdefault("chat_" + t["id"], [])
n = st.session_state.get("tutor_n", 0)
for m in hist:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
prompt = st.chat_input("Ask a question or answer the tutor", max_chars=tutor.MAX_IN)
if not hist and st.button("▶ Start lesson", type="primary"):
    prompt = tutor.START
if prompt:
    if n >= tutor.MAX_MSGS:
        st.error(t("Session limit reached. Log out and back in to reset."))
    else:
        with st.spinner("Thinking..."):
            out, err = tutor.ask(t, hist, prompt)
        if err:
            st.error(err)
        else:
            hist += [{"role": "user", "content": tutor.clean(prompt)},
                     {"role": "assistant", "content": out}]
            st.session_state.tutor_n = n + 1
            st.rerun()
