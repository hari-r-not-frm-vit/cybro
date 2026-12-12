from frontend.translate import t
import streamlit as st
from core import track, xp, badges

u = st.session_state.user
recs = track.records(u)
x = xp.total(recs)
lv = xp.level(x)
st.header(t("🏆 My Progress"))
if u["guest"]:
    st.info(t("Guest progress is lost when the tab closes. Register to keep it."))

c1, c2 = st.columns(2)
c1.metric("Level", lv["level"])
c2.metric("XP", x)
st.progress(lv["pct"])
st.caption("Max level reached." if lv["next"] is None
           else f"{lv['next'] - x} XP to level {lv['level'] + 1}")

count = lambda k: sum(1 for r in recs if r["kind"] == k)
q = [r["score"] for r in recs if r["kind"] == "quiz"]
st.write(f"Inbox emails: {count('inbox')} | Daily challenges: {count('daily')} | "
         f"Quiz best: {max(q) if q else 'not taken'}")

st.subheader(t("Badges"))
got = set(badges.earned(recs))
for bid, name, desc, _ in badges.BADGES:
    st.write(("🏅 **" + name + "**" if bid in got else "🔒 " + name) + f": {desc}")
