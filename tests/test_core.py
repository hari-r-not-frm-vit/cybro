import pytest
from core import db, auth

@pytest.fixture(autouse=True)
def tmpdb(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB", str(tmp_path / "t.db"))
    db.init()

def test_hash_not_plaintext():
    h = auth.hash_pw("secret123")
    assert "secret123" not in h and auth.check_pw("secret123", h)
    assert not auth.check_pw("wrong", h)

def test_hash_salted():
    assert auth.hash_pw("same") != auth.hash_pw("same")

def test_register_login():
    uid, err = auth.register("alice", "password1")
    assert uid and not err
    assert auth.login("alice", "password1") == uid
    assert auth.login("alice", "bad") is None
    assert auth.login("nobody", "password1") is None

def test_duplicate_and_validation():
    auth.register("bob", "password1")
    assert auth.register("BOB", "password1")[0] is None
    assert auth.register("a", "password1")[0] is None
    assert auth.register("carol", "short")[0] is None

def test_sql_injection_username():
    auth.register("dave", "password1")
    assert auth.login("' OR '1'='1", "x") is None

def test_isolation_and_dupes():
    a, _ = auth.register("user1", "password1")
    b, _ = auth.register("user2", "password1")
    assert db.save_progress(a, "quiz", "q1", 5) is True
    assert db.save_progress(a, "quiz", "q1", 5) is False
    assert db.get_progress(b) == []
    assert len(db.get_progress(a)) == 1
