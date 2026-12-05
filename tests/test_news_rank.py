import pytest
from core import db
from news import rank, store

NOW = rank.datetime(2026, 12, 20, 12, 0, tzinfo=rank.IST)  # Sunday

def it(ts, title="t", s=""):
    return {"title": title, "summary": s, "link": "https://x/" + ts + title,
            "source": "S", "ts": ts}

ITEMS = [it("2026-12-20T01:00:00+05:30"), it("2026-12-15T10:00:00+05:30"),
         it("2026-12-02T10:00:00+05:30"), it("2026-03-01T10:00:00+05:30"),
         it("2025-12-31T10:00:00+05:30")]

def test_windows_nested():
    n = {k: len(rank.window(ITEMS, k, NOW)) for k in rank.KINDS}
    assert n == {"today": 1, "week": 2, "month": 3, "year": 4}

def test_ist_midnight_boundary():
    assert len(rank.window([it("2026-12-20T00:00:00+05:30")], "today", NOW)) == 1
    assert len(rank.window([it("2026-12-19T23:59:59+05:30")], "today", NOW)) == 0

def test_bad_timestamps_ignored():
    bad = [it(""), it("garbage")]
    assert rank.window(bad, "year", NOW) == []
    assert rank.monthly(bad, 2026) == [0] * 12

def test_monthly():
    n = rank.monthly(ITEMS, 2026)
    assert len(n) == 12 and n[11] == 3 and n[2] == 1 and sum(n) == 4

def test_best_first():
    a = it("2026-12-20T02:00:00+05:30", "Minor update released")
    b = it("2026-12-20T01:00:00+05:30", "Critical zero-day hits UPI in India")
    assert rank.window([a, b], "today", NOW)[0] is b

@pytest.fixture
def tmpdb(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB", str(tmp_path / "t.db"))
    db.init()

def test_store_dedupes_and_skips_no_ts(tmpdb):
    a = it("2026-12-01T00:00:00+00:00")
    store.save([a, a, it("")])
    store.save([a])
    assert len(store.load()) == 1
