from scanner import evaluate
from scanner.analyze import analyze

def test_eval_thresholds():
    r = evaluate.run()
    assert r["recall"] >= 0.7 and r["fp_rate"] <= 0.25

def test_hindi_scam_and_safe():
    assert analyze("आपका खाता बंद हो जाएगा, ओटीपी बताएं")["score"] >= 20
    assert analyze("आपका ओटीपी 482913 है। इसे किसी के साथ साझा न करें।")["score"] < 20
