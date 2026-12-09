import json
from pathlib import Path
from scanner.analyze import analyze

F = Path(__file__).resolve().parent.parent / "data" / "eval.json"
TH = 20  # score >= TH counts as "flagged"

def run(path=F):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    tp = fn = tn = fp = 0
    miss, alarms, by = [], [], {}
    for d in data:
        s = analyze(d["t"]).get("score", 0)
        scam, pred = d["l"] == "scam", s >= TH
        b = by.setdefault(d["lang"], [0, 0])
        b[0] += pred == scam
        b[1] += 1
        if scam and pred: tp += 1
        elif scam: fn += 1; miss.append((s, d))
        elif pred: fp += 1; alarms.append((s, d))
        else: tn += 1
    return {"n": len(data), "acc": (tp + tn) / len(data),
            "recall": tp / max(tp + fn, 1), "fp_rate": fp / max(fp + tn, 1),
            "by": by, "miss": miss, "alarms": alarms}

if __name__ == "__main__":
    r = run()
    print(f"n={r['n']} accuracy={r['acc']:.0%} scams-caught={r['recall']:.0%} false-alarms={r['fp_rate']:.0%}")
    for k, (ok, n) in r["by"].items():
        print(f"  {k}: {ok}/{n} correct")
    for t, L in (("MISSED SCAMS", r["miss"]), ("FALSE ALARMS", r["alarms"])):
        print(t)
        for s, d in L:
            print(f"  [{s}] {d['lang']}: {d['t'][:70]}")
