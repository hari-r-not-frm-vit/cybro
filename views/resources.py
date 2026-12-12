from frontend.translate import t
import streamlit as st

st.header(t("🔗 Official Resources"))
st.caption("External government sites. Type or verify each address yourself before trusting it.")
L = [("Stay Safe Online (MeitY/ISEA)", "https://www.staysafeonline.in",
      "Videos, brochures, posters and awareness topics."),
     ("National Cyber Crime Reporting Portal", "https://cybercrime.gov.in",
      "File a cybercrime complaint."),
     ("Cyber Swachhta Kendra", "https://www.csk.gov.in",
      "Botnet cleaning and free security tools."),
     ("Information Security Awareness", "https://www.infosecawareness.in",
      "More awareness material.")]
for n, u, d in L:
    st.link_button(n, u)
    st.caption(d)
st.info(t("Emergency: call 1930 if you lost money to online fraud."))
