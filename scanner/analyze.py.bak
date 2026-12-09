from scanner.rules import RULES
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
    text = text.replace("\x00", "")
    findings, score = [], 0
    for flag, rx, w, why in RULES:
        if rx.search(text):
            findings.append({"flag": flag, "why": why})
            score += w
    urls = safe_url.extract(text)
    link_score = 0
    for u in urls:
        for flag, why, w in safe_url.check(u):
            findings.append({"flag": flag, "why": why, "url": u})
            link_score += w
    score = min(100, score + min(40, link_score))
    return {"score": score, "category": category(score),
            "findings": findings, "urls": urls, "limits": LIMITS}
