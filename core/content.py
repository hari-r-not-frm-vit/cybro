import json
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "data"

def load(name):
    try:
        return json.loads((D / name).read_text(encoding="utf-8"))
    except Exception:
        return []

def guide(name):
    try:
        return (D / "guides" / f"{name}.md").read_text(encoding="utf-8")
    except Exception:
        return "Guide not found."

def grade(questions, picked):
    """picked = list of option indexes. Returns number correct."""
    return sum(1 for q, p in zip(questions, picked) if p == q["answer"])
