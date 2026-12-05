from core import content

def _n(r, kind, pred=lambda s: True):
    return sum(1 for x in r if x["kind"] == kind and pred(x["score"]))

def _inbox_all(r):
    t = len(content.load("inbox.json"))
    return t > 0 and _n(r, "inbox", lambda s: s == 1) >= t

BADGES = [
    ("first_step", "First Step", "Complete any activity.", lambda r: len(r) >= 1),
    ("phish_spotter", "Phish Spotter", "Judge 3 inbox emails correctly.",
     lambda r: _n(r, "inbox", lambda s: s == 1) >= 3),
    ("inbox_master", "Inbox Master", "Judge every inbox email correctly.", _inbox_all),
    ("quiz_pass", "Quiz Pass", "Score 70%+ on the quiz.",
     lambda r: _n(r, "quiz", lambda s: s >= 70) >= 1),
    ("quiz_ace", "Quiz Ace", "Score 100% on the quiz.",
     lambda r: _n(r, "quiz", lambda s: s == 100) >= 1),
    ("daily_3", "Daily Habit", "Complete 3 daily challenges.",
     lambda r: _n(r, "daily") >= 3),
]

def earned(records):
    return [b[0] for b in BADGES if b[3](records)]
