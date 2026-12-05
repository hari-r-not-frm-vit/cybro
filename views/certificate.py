import streamlit as st
from core import track, cert

u = st.session_state.user
st.header("🎓 Certificate")
if u["guest"]:
    st.info("Register an account to earn a certificate.")
    st.stop()
recs = track.records(u)
ok, miss = cert.check(recs)
if not ok:
    st.warning("Not eligible yet:")
    for m in miss:
        st.write("• " + m)
else:
    st.success("You qualify!")
    st.download_button("Download certificate (HTML)", cert.build(u["name"], recs),
                       file_name="cybro_certificate.html", mime="text/html")
    st.caption("Open it in Chrome. Print > Save as PDF if you want a PDF.")
