import re
import os
# OCR-safe env
os.environ.setdefault("OMP_THREAD_LIMIT", "1")
import io
from PIL import Image
from scanner.rules import RULES as _R
from scanner.rules_in import RULES_IN
RULES = _R + RULES_IN
from scanner import safe_url

MAX_LEN = 5000
LIMITS = ("This is a heuristic check, not proof. Real messages can score "
          "high (false positive) and clever scams can score low. "
          "When unsure, contact the organisation using its official app or number.")

def category(score):
    if score < 20: return "Low"
    if score < 45: return "Medium"
    if score < 70: return "High"
    return "Critical"

def analyze(text):
    if not isinstance(text, str) or not text.strip():
        return {"error": "Paste a message first."}
    if len(text) > MAX_LEN:
        return {"error": f"Too long (max {MAX_LEN} characters)."}
    text = " ".join(text.replace("\x00", "").split())
    findings, score = [], 0
    seen = set()
    for flag, rx, w, why in RULES:
        if flag not in seen and rx.search(text):
            seen.add(flag)
            findings.append({"flag": flag, "why": why})
            score += w
    doms = {d.lower() for d in re.findall(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)", text)}
    if len(doms) >= 2:
        findings.append({"flag": "Sender and recipient differ", "why": "Addresses from different organisations appear. Check the sender is who they claim to be."})
        score += 10
    urls = safe_url.extract(text)
    link_score = 0
    for u in urls:
        for flag, why, w in safe_url.check(u):
            findings.append({"flag": flag, "why": why, "url": u})
            link_score += w
    score = min(100, score + min(40, link_score))
    return {"score": score, "category": category(score),
            "findings": findings, "urls": urls, "limits": LIMITS}
