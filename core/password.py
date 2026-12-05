import math, re

COMMON = {"password", "123456", "12345678", "123456789", "qwerty", "iloveyou",
          "admin", "welcome", "letmein", "abc123", "111111", "india", "india123"}
LABELS = ["Very weak", "Weak", "Fair", "Good", "Strong"]

def check(pw):
    """Local only. Never stores, logs or sends the password."""
    if not pw:
        return None
    n = len(pw)
    low = pw.lower()
    if low in COMMON or low.rstrip("0123456789!@#") in COMMON:
        return {"score": 0, "label": LABELS[0],
                "tips": ["This is a very common password. Never use it."]}
    pool = (26 * bool(re.search("[a-z]", pw)) + 26 * bool(re.search("[A-Z]", pw))
            + 10 * bool(re.search(r"\d", pw)) + 32 * bool(re.search(r"[^A-Za-z0-9]", pw)))
    bits = n * math.log2(pool) if pool else 0
    if len(set(pw)) <= n / 3:
        bits *= 0.5
    score = 0 if bits < 28 else 1 if bits < 36 else 2 if bits < 60 else 3 if bits < 80 else 4
    tips = []
    if n < 12:
        tips.append("Use 12 or more characters.")
    if not (re.search("[a-z]", pw) and re.search("[A-Z]", pw)):
        tips.append("Mix upper and lower case.")
    if not re.search(r"\d", pw) or not re.search(r"[^A-Za-z0-9]", pw):
        tips.append("Add digits and symbols, or use a long passphrase.")
    if len(set(pw)) <= n / 3:
        tips.append("Avoid repeated characters.")
    if score < 4:
        tips.append("Best: 4+ random words, unique per account, in a password manager.")
    return {"score": score, "label": LABELS[score], "tips": tips}
