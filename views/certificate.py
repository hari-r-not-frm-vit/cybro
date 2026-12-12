from frontend.translate import t
import streamlit as st
from core import track, cert

u = st.session_state.user
st.header(t("🎓 Certificate"))
if u["guest"]:
    st.info(t("Register an account to earn a certificate."))
    st.stop()
recs = track.records(u)
ok, miss = cert.check(recs)
if not ok:
    st.warning(t("Not eligible yet:"))
    for m in miss:
        st.write("• " + m)
else:
    st.success(t("You qualify!"))
    st.download_button("Download certificate (HTML)", cert.build(u["name"], recs),
                       file_name="cybro_certificate.html", mime="text/html")
    st.caption("Open it in Chrome. Print > Save as PDF if you want a PDF.")
