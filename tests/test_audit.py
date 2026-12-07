import os, pytest
from defusedxml import ElementTree as ET
from defusedxml.common import DefusedXmlException
from core import db, auth, throttle, password
from news import feed
from frontend.components import esc

@pytest.fixture(autouse=True)
def tmpdb(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB", str(tmp_path / "t.db"))
    db.init()

def test_lockout_after_5_failures():
    auth.register("alice", "password1")
    for _ in range(5):
        assert auth.login("alice", "bad") is None
    assert auth.login("alice", "password1") is None  # locked

def test_lockout_expires():
    for _ in range(5):
        throttle.fail("bob", now=1000)
    assert throttle.locked("bob", now=1001)
    assert not throttle.locked("bob", now=1000 + throttle.WINDOW + 1)

def test_success_resets_counter():
    uid, _ = auth.register("carol", "password1")
    for _ in range(4):
        auth.login("carol", "bad")
    assert auth.login("carol", "password1") == uid
    for _ in range(4):
        auth.login("carol", "bad")
    assert auth.login("carol", "password1") == uid

def test_unknown_user_and_long_input():
    assert auth.login("ghost", "x" * 10000) is None
    assert auth.login("g" * 10000, "x") is None

def test_password_length_bounds():
    assert auth.register("longpw1", "a" * 128)[0] is not None
    assert auth.register("longpw2", "a" * 129)[0] is None

def test_password_checker_huge_input():
    assert password.check("a" * 100000) is not None

def test_db_file_private():
    assert os.stat(db.DB).st_mode & 0o777 == 0o600

class Fake:
    def __init__(s, b): s.b = b
    def __enter__(s): return s
    def __exit__(s, *a): pass
    def read(s, n=-1): return s.b

XML = (b"<rss><channel>"
       b"<item><title>bad</title><link>javascript:alert(1)</link></item>"
       b"<item><title>ok</title><link>https://ok.example/x</link>"
       b"<pubDate>Mon, 01 Dec 2026 10:00:00 +0000</pubDate></item>"
       b"</channel></rss>")

def test_feed_rejects_non_http_links(monkeypatch):
    monkeypatch.setattr(feed, "urlopen", lambda req, timeout=0: Fake(XML))
    items = feed._fetch("T", "http://x")
    assert len(items) == 1 and items[0]["link"].startswith("https://")

def test_feed_all_sources_down(monkeypatch):
    def boom(*a, **k): raise OSError("down")
    monkeypatch.setattr(feed, "_fetch", boom)
    assert feed.get_items() == []

def test_feed_one_source_down(monkeypatch):
    from datetime import datetime, timezone
    def f(src, url):
        if src == "The Hacker News":
            raise OSError("down")
        return [{"title": "t", "link": "https://a.example", "summary": "",
                 "source": src, "dt": datetime(2026, 12, 1, tzinfo=timezone.utc), "date": ""}]
    monkeypatch.setattr(feed, "_fetch", f)
    assert len(feed.get_items()) == len(feed.FEEDS) - 1

def test_feed_malformed_xml(monkeypatch):
    monkeypatch.setattr(feed, "urlopen", lambda req, timeout=0: Fake(b"<rss><item>"))
    assert feed.get_items() == []

def test_xml_entities_blocked():
    evil = b'<!DOCTYPE x [<!ENTITY a "boom">]><x>&a;</x>'
    with pytest.raises(DefusedXmlException):
        ET.fromstring(evil)

def test_clean_strips_tags():
    assert "<" not in feed._clean("<script>x</script>hi <b>there</b>")

def test_esc():
    assert esc("<img src=x onerror=1>") == "&lt;img src=x onerror=1&gt;"
    assert esc(None) == ""
