import pytest
from core import cert, content

def R(kind, ref, score, created="2026-12-05 10:00:00"):
    return {"kind": kind, "ref": ref, "score": score, "created": created}

def full(q=70):
    return ([R("quiz", "main", q), R("daily", "2026-12-05", 1)]
            + [R("inbox", e["id"], 0) for e in content.load("inbox.json")])

def test_empty_not_eligible():
    ok, miss = cert.check([])
    assert not ok and len(miss) == 3

def test_quiz_boundary():
    assert cert.check(full(70))[0] is True
    assert cert.check(full(69))[0] is False

def test_partial_inbox_not_eligible():
    r = [x for x in full() if x["ref"] != "e1"]
    assert cert.check(r)[0] is False

def test_no_daily_not_eligible():
    r = [x for x in full() if x["kind"] != "daily"]
    assert cert.check(r)[0] is False

def test_build_ok():
    h = cert.build("alice", full())
    assert "alice" in h and "2026-12-05" in h

def test_build_refuses_ineligible():
    with pytest.raises(ValueError):
        cert.build("alice", full(10))

def test_name_escaped():
    h = cert.build("<script>x</script>", full())
    assert "<script>" not in h and "&lt;script&gt;" in h
