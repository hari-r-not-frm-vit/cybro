import pytest
from core import db, auth, content, track

@pytest.fixture(autouse=True)
def tmpdb(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB", str(tmp_path / "t.db"))
    db.init()

def test_data_valid():
    for e in content.load("inbox.json"):
        assert {"id", "from", "subject", "body", "phish", "why"} <= e.keys()
    for q in content.load("quiz.json"):
        assert 0 <= q["answer"] < len(q["options"])
    assert len(content.load("scams.json")) >= 5
    assert content.load("reporting.json")["steps"]

def test_guides_exist():
    for g in ["beginner", "advanced", "safe_browsing", "passwords",
              "social_eng", "account_protect", "incident"]:
        assert content.guide(g) != "Guide not found."

def test_grade_boundaries():
    qs = content.load("quiz.json")
    assert content.grade(qs, [q["answer"] for q in qs]) == len(qs)
    assert content.grade(qs, [(q["answer"] + 1) % len(q["options"]) for q in qs]) == 0

def test_progress_persists_and_dedupes():
    uid, _ = auth.register("alice", "password1")
    u = {"id": uid, "guest": False}
    assert track.done(u, "quiz", "main", 80) is True
    assert track.done(u, "quiz", "main", 100) is False
    assert track.refs(u, "quiz") == {"main"}

def test_user_isolation():
    a, _ = auth.register("user1", "password1")
    b, _ = auth.register("user2", "password1")
    track.done({"id": a, "guest": False}, "inbox", "e1", 1)
    assert track.refs({"id": b, "guest": False}, "inbox") == set()

def test_guest_session_only():
    g = {"id": None, "guest": True}
    assert track.done(g, "inbox", "e1", 1) is True
    assert track.done(g, "inbox", "e1", 1) is False
    assert track.refs(g, "inbox") == {"e1"}
    assert db.get_progress(1) == []
