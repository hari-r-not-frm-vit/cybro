from frontend.translate import t
import streamlit as st
import io
from PIL import Image, ImageOps
from scanner.analyze import analyze, MAX_LEN
from core import ocr
from core.agent import agent_decision 

def show(r):
    if "error" in r:
        st.warning(r["error"])
        return
    st.metric("Risk score", f"{r['score']}/100", r["category"], delta_color="off")
    st.progress(r["score"] / 100)
    if not r["findings"]:
        st.success(t("No known scam patterns matched. That does not mean the message is safe."))
    for f in r["findings"]:
        st.markdown(f"**⚠ {f['flag']}**")
        st.caption(f["why"])
        if "url" in f:
            st.code(f["url"], language=None)
    st.info(r["limits"])

st.header(t("🔍 Scam Scanner"))
st.caption("Links are never opened. Nothing you submit is stored.")
t1, t2 = st.tabs(["Paste text", "Upload screenshot"])

with t1:
    txt = st.text_area("Message", height=180, max_chars=MAX_LEN)
    if st.button("Analyze"):
        st.markdown(agent_decision(txt))

with t2:
    st.caption("Hide names, phone numbers and account details before uploading. "
               "The image is read in memory and never saved.")
    # if not ocr.available():
    # st.warning(t("Screenshot reading is not set up on this server."))
    up = st.file_uploader("Screenshot (PNG, JPG, WEBP, max 3 MB)",
                          type=["png", "jpg", "jpeg", "webp"])
    if up is not None and st.button("Read and analyze"):
        try:
            img = Image.open(io.BytesIO(up.getvalue())).convert("L")
            if img.width < 1000:
                img = img.resize((img.width * 2, img.height * 2), Image.Resampling.LANCZOS)
            import numpy as np
            if np.mean(np.array(img)) < 128:
                img = ImageOps.invert(img)
            import pytesseract
            text = pytesseract.image_to_string(img, lang="eng+hin", config="--psm 6", timeout=30)
            err = None
        except Exception as e:
            text, err = "", f"Could not read image: {e}" 
        if err:
            st.warning(err)
        else:
            st.text_area("Text read from the image (OCR can misread characters)",
                         value=text, height=160, disabled=True)
            st.markdown(agent_decision(text))
