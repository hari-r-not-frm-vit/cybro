from datetime import date, datetime, timezone
from core import daily, content

def test_data_valid():
    qs = content.load("challenges.json")
    assert len(qs) >= 7
    for q in qs:
        assert 0 <= q["answer"] < len(q["options"])

def test_deterministic_and_rotates():
    d = date(2026, 12, 5)
    assert daily.challenge(d) == daily.challenge(d)
    assert daily.challenge(d) != daily.challenge(date(2026, 12, 6))

def test_ist_midnight_boundary():
    before = datetime(2026, 12, 5, 18, 29, tzinfo=timezone.utc)  # 23:59 IST
    after = datetime(2026, 12, 5, 18, 31, tzinfo=timezone.utc)   # 00:01 IST next day
    assert daily.today(before) == date(2026, 12, 5)
    assert daily.today(after) == date(2026, 12, 6)

def test_ref_and_grade():
    assert daily.ref(date(2026, 12, 5)) == "2026-12-05"
    ch = {"answer": 1}
    assert daily.grade(ch, 1) is True
    assert daily.grade(ch, 0) is False
