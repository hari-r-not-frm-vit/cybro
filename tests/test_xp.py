import pytest
from core import db, auth, track, xp, badges, content

@pytest.fixture(autouse=True)
def tmpdb(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB", str(tmp_path / "t.db"))
    db.init()

def R(kind, ref, score):
    return {"kind": kind, "ref": ref, "score": score, "created": ""}

def test_level_boundaries():
    assert xp.level(0)["level"] == 1
    assert xp.level(49)["level"] == 1
    assert xp.level(50)["level"] == 2
    assert xp.level(119)["level"] == 2
    assert xp.level(120)["level"] == 3
    assert xp.level(500)["level"] == 6 and xp.level(500)["next"] is None
    assert xp.level(-5)["level"] == 1

def test_xp_values():
    assert xp.xp_for(R("inbox", "e1", 1)) == 10
    assert xp.xp_for(R("inbox", "e1", 0)) == 2
    assert xp.xp_for(R("quiz", "main", 100)) == 50
    assert xp.xp_for(R("quiz", "main", 150)) == 50
    assert xp.xp_for(R("quiz", "main", -5)) == 0
    assert xp.xp_for(R("daily", "d", 1)) == 20
    assert xp.xp_for(R("daily", "d", 0)) == 0
    assert xp.xp_for(R("other", "x", 99)) == 0

def test_no_duplicate_xp():
    uid, _ = auth.register("alice", "password1")
    u = {"id": uid, "guest": False}
    track.done(u, "daily", "2026-12-05", 1)
    track.done(u, "daily", "2026-12-05", 1)
    assert xp.total(track.records(u)) == 20

def test_xp_isolation():
    a, _ = auth.register("user1", "password1")
    b, _ = auth.register("user2", "password1")
    track.done({"id": a, "guest": False}, "quiz", "main", 100)
    assert xp.total(track.records({"id": b, "guest": False})) == 0

def test_guest_xp():
    g = {"id": None, "guest": True}
    track.done(g, "inbox", "e1", 1)
    track.done(g, "inbox", "e1", 1)
    assert xp.total(track.records(g)) == 10

def test_badges():
    assert badges.earned([]) == []
    assert "first_step" in badges.earned([R("quiz", "main", 0)])
    two = [R("inbox", f"e{i}", 1) for i in (1, 2)]
    three = [R("inbox", f"e{i}", 1) for i in (1, 2, 3)]
    assert "phish_spotter" not in badges.earned(two)
    assert "phish_spotter" in badges.earned(three)
    assert "inbox_master" not in badges.earned(three)
    allr = [R("inbox", e["id"], 1) for e in content.load("inbox.json")]
    assert "inbox_master" in badges.earned(allr)
    assert "quiz_pass" in badges.earned([R("quiz", "main", 70)])
    assert "quiz_pass" not in badges.earned([R("quiz", "main", 69)])
    assert "quiz_ace" in badges.earned([R("quiz", "main", 100)])
    assert "daily_3" not in badges.earned([R("daily", "a", 1), R("daily", "b", 1)])
    assert "daily_3" in badges.earned([R("daily", c, 0) for c in "abc"])
