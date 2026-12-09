import streamlit as st
from scanner.analyze import analyze, MAX_LEN
from core import ocr

def show(r):
    if "error" in r:
        st.warning(r["error"])
        return
    st.metric("Risk score", f"{r['score']}/100", r["category"], delta_color="off")
    st.progress(r["score"] / 100)
    if not r["findings"]:
        st.success("No known scam patterns matched. That does not mean the message is safe.")
    for f in r["findings"]:
        st.markdown(f"**⚠ {f['flag']}**")
        st.caption(f["why"])
        if "url" in f:
            st.code(f["url"], language=None)
    st.info(r["limits"])

st.header("🔍 Scam Scanner")
st.caption("Links are never opened. Nothing you submit is stored.")
t1, t2 = st.tabs(["Paste text", "Upload screenshot"])

with t1:
    txt = st.text_area("Message", height=180, max_chars=MAX_LEN)
    if st.button("Analyze"):
        show(analyze(txt))

with t2:
    st.caption("Hide names, phone numbers and account details before uploading. "
               "The image is read in memory and never saved.")
    if not ocr.available():
        st.warning("Screenshot reading is not set up on this server.")
    up = st.file_uploader("Screenshot (PNG, JPG, WEBP, max 3 MB)",
                          type=["png", "jpg", "jpeg", "webp"])
    if up is not None and st.button("Read and analyze"):
        text, err = ocr.extract(up.getvalue())
        if err:
            st.warning(err)
        else:
            st.text_area("Text read from the image (OCR can misread characters)",
                         value=text, height=160, disabled=True)
            show(analyze(text))
