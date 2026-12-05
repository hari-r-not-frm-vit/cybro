import streamlit as st
from scanner.analyze import analyze, MAX_LEN

st.header("🔍 Scam Scanner")
st.caption("Paste a suspicious SMS, email or WhatsApp message. Links are never opened.")
txt = st.text_area("Message", height=180, max_chars=MAX_LEN)

if st.button("Analyze"):
    r = analyze(txt)
    if "error" in r:
        st.warning(r["error"])
    else:
        st.metric("Risk score", f"{r['score']}/100", r["category"], delta_color="off")
        st.progress(r["score"] / 100)
        if not r["findings"]:
            st.success("No known warning signs found. Stay careful anyway.")
        for f in r["findings"]:
            st.markdown(f"**⚠ {f['flag']}**")
            st.caption(f["why"])
            if "url" in f:
                st.code(f["url"], language=None)
        st.info(r["limits"])
