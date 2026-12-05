import streamlit as st
from core import db, auth, throttle
from frontend import theme, popup
from frontend.components import hero

st.set_page_config(page_title="CYBRO", page_icon="🛡️", layout="wide")
db.init()
theme.inject()

def gate():
    hero("CYBRO", "Cybersecurity awareness for every Indian. Learn it. Scan it. Stop it.",
         badge="🛡️ WELCOME")
    _, mid, _ = st.columns([1, 1.6, 1])
    with mid:
        t1, t2, t3 = st.tabs(["Login", "Register", "Guest"])
        with t1:
            with st.form("login"):
                u = st.text_input("Username")
                p = st.text_input("Password", type="password")
                if st.form_submit_button("Login"):
                    if throttle.locked((u or "")[:64]):
                        st.error("Too many failed attempts. Try again in 10 minutes.")
                    else:
                        uid = auth.login(u, p)
                        if uid:
                            st.session_state.user = {"id": uid, "name": u, "guest": False}
                            st.rerun()
                        st.error("Invalid credentials")
        with t2:
            with st.form("reg"):
                u = st.text_input("Choose username")
                p = st.text_input("Choose password", type="password")
                if st.form_submit_button("Create account"):
                    uid, err = auth.register(u, p)
                    if err:
                        st.error(err)
                    else:
                        st.session_state.user = {"id": uid, "name": u, "guest": False}
                        st.rerun()
        with t3:
            st.write("Guest progress is not saved after you close the tab.")
            if st.button("Continue as guest", type="primary"):
                st.session_state.user = {"id": None, "name": "Guest", "guest": True}
                st.rerun()

def logout():
    st.session_state.clear()

if "user" not in st.session_state:
    gate()
else:
    st.sidebar.markdown("### 🛡️ CYBRO")
    st.sidebar.write(f"👤 {st.session_state.user['name']}")
    if st.sidebar.button("🎯 Daily challenge"):
        popup.daily_dialog()
    st.sidebar.button("Logout", on_click=logout)
    nav = st.navigation([
        st.Page("views/home.py", title="Home", icon="🏠"),
        st.Page("views/daily.py", title="Daily", icon="📅"),
        st.Page("views/scanner.py", title="Scanner", icon="🔍"),
        st.Page("views/news.py", title="Incidents", icon="🚨"),
        st.Page("views/inbox_sim.py", title="Inbox Simulator", icon="📧"),
        st.Page("views/password.py", title="Password Check", icon="🔑"),
        st.Page("views/scam_shield.py", title="Scam Shield", icon="🛡️"),
        st.Page("views/topics.py", title="Topics A-Z", icon="📖"),
        st.Page("views/pledge.py", title="Pledge", icon="✍️"),
        st.Page("views/resources.py", title="Resources", icon="🔗"),
        st.Page("views/topics.py", title="Topics A-Z", icon="📖"),
        st.Page("views/pledge.py", title="Pledge", icon="✍️"),
        st.Page("views/resources.py", title="Resources", icon="🔗"),
        st.Page("views/quiz.py", title="Quiz", icon="🧠"),
        st.Page("views/guides.py", title="Guides", icon="📚"),
        st.Page("views/report.py", title="Report", icon="📣"),
        st.Page("views/progress.py", title="Progress", icon="🏆"),
        st.Page("views/certificate.py", title="Certificate", icon="🎓"),
    ])
    nav.run()
