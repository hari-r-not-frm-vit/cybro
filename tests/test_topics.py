from datetime import date
from core import topics, jagrookta, xp

def test_data_valid():
    ts = topics.all_topics()
    assert len(ts) >= 20
    assert len({t["id"] for t in ts}) == len(ts)

def test_search_and_filter():
    ts = topics.all_topics()
    assert any(t["id"] == "upi" for t in topics.search(ts, "UPI"))
    assert all(t["cat"] == "Attacks" for t in topics.search(ts, "", "Attacks"))
    assert topics.search(ts, "zzzznotfound") == []
    assert len(topics.search(ts, "x" * 1000)) == 0

def test_first_wednesday():
    assert jagrookta.is_day(date(2026, 12, 2)) is True
    assert jagrookta.is_day(date(2026, 12, 9)) is False
    assert jagrookta.is_day(date(2026, 12, 3)) is False

def test_next_day():
    assert jagrookta.next_day(date(2026, 12, 6)) == date(2027, 1, 6)
    assert jagrookta.next_day(date(2026, 12, 2)) == date(2026, 12, 2)
    assert jagrookta.next_day(date(2026, 11, 20)) == date(2026, 12, 2)

def test_xp():
    assert xp.xp_for({"kind": "topic", "score": 1}) == 2
    assert xp.xp_for({"kind": "pledge", "score": 1}) == 10
