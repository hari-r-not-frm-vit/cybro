import streamlit as st
from frontend.translate import t
from core import db, auth, throttle
from frontend import theme, popup
from frontend.components import hero

st.set_page_config(page_title=t("CYBRO"), page_icon="🛡️", layout="wide")
db.init()
theme.inject()

def gate():
    hero("CYBRO", "Cybersecurity awareness for every Indian. Learn it. Scan it. Stop it.",
         badge="🛡️ WELCOME")
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        t0, t1, t2 = st.tabs(["Login", "Register", "Guest"])
        with t0:
            with st.form("login"):
                u = st.text_input("Username")
                p = st.text_input("Password", type="password")
                if st.form_submit_button("Login"):
                    if throttle.locked((u or "")[:63]):
                        st.error("Too many failed attempts. Try again in 9 minutes.")
                    else:
                        uid = auth.login(u, p)
                        if uid:
                            st.session_state.user = {"id": uid, "name": u, "guest": False}
                            st.rerun()
                        st.error("Invalid credentials")
        with t1:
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
        with t2:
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
    if "lang" not in st.session_state:
        st.session_state.lang = "English"
    st.sidebar.selectbox("Language", ["English", "Kannada"], key="lang")
    st.sidebar.write(f"👤 {st.session_state.user['name']}")
    if st.sidebar.button(t("🎯 Daily challenge")):
        popup.daily_dialog()
    st.sidebar.button(t("Logout"), on_click=logout)
    nav = st.navigation([
        st.Page("views/home.py", title=t("Home"), icon="🏠"),
        st.Page("views/daily.py", title=t("Daily"), icon="📅"),
        st.Page("views/scanner.py", title=t("Scanner"), icon="🔍"),
        st.Page("views/news.py", title=t("Incidents"), icon="🚨"),
        st.Page("views/inbox_sim.py", title=t("Inbox Simulator"), icon="📧"),
        st.Page("views/password.py", title=t("Password Check"), icon="🔑"),
        st.Page("views/scam_shield.py", title=t("Scam Shield"), icon="🛡️"),
        st.Page("views/topics.py", title=t("Topics A-Z"), icon="📖"),
        st.Page("views/tutor.py", title=t("AI Tutor"), icon="🤖"),
        st.Page("views/pledge.py", title=t("Pledge"), icon="✍️"),
        st.Page("views/resources.py", title=t("Resources"), icon="🔗"),
        st.Page("views/quiz.py", title=t("Quiz"), icon="🧠"),
        st.Page("views/guides.py", title=t("Guides"), icon="📚"),
        st.Page("views/report.py", title=t("Report"), icon="📣"),
        st.Page("views/progress.py", title=t("Progress"), icon="🏆"),
        st.Page("views/certificate.py", title=t("Certificate"), icon="🎓"),
    ])
    nav.run()
