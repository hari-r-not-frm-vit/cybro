from frontend.translate import t
import streamlit as st
from core import content, track

u = st.session_state.user
st.header(t("📧 Phishing Inbox Simulator"))
st.caption("All emails are fictional examples, not real incidents.")
seen = track.refs(u, "inbox")

for e in content.load("inbox.json"):
    mark = "✅ " if e["id"] in seen else ""
    with st.expander(f"{mark}{e['subject']}"):
        st.text(f"From: {e['from']}")
        st.text(e["body"])
        with st.form(f"f_{e['id']}"):
            pick = st.radio("Your verdict", ["Phishing", "Legitimate"],
                            index=None, key=f"p_{e['id']}")
            if st.form_submit_button("Check") and pick:
                ok = (pick == "Phishing") == e["phish"]
                track.done(u, "inbox", e["id"], int(ok))
                (st.success if ok else st.error)("Correct!" if ok else "Not quite.")
                st.write(e["why"])
