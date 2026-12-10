# core/agent.py

import re

# =========================
# 🎯 Scam Categories
# =========================
SCAM_CATEGORIES = {
    "banking": ["bank", "account", "blocked", "suspend", "verify", "kyc"],
    "otp": ["otp", "code", "verification", "pin"],
    "lottery": ["won", "prize", "lottery", "reward"],
    "job": ["earn", "salary", "income", "work", "job", "fee", "payment"],
    "tech_support": ["virus", "infected", "support", "call"],
}

# =========================
# 🔍 URL Extract
# =========================
def extract_url(text):
    pattern = r"(https?://[^\s]+)"
    match = re.search(pattern, text)
    return match.group(0) if match else None


# =========================
# 🔍 Scam Detection Logic
# =========================
def detect_scam(text):
    text_lower = text.lower()
    score = 0
    category = "unknown"

    # Prevent double-counting the same word
    for cat, keywords in SCAM_CATEGORIES.items():
        matched = [word for word in keywords if word in text_lower]
        if matched:
            score += (len(matched) * 10)
            category = cat

    if any(w in text_lower for w in ["urgent", "immediately", "blocked", "suspend"]):
        score += 25

    if any(w in text_lower for w in ["₹", "rs", "fee", "payment"]):
        score += 20

    # Better phone number regex (Indian format)
    if re.search(r"(?:\+91[\-\s]?)?[6-9]\d{9}", text): 
        score += 10

    # Cap at 100
    confidence = min(score, 100)
    
    # If they have a lot of matches, force high confidence
    if score > 30:
        confidence = max(confidence, 85)

    return category, confidence


# =========================
# 🧠 Explanation Generator
# =========================
def generate_explanation(text, category):
    text_lower = text.lower()

    reasons = []
    flags = []

    if "urgent" in text_lower or "immediately" in text_lower:
        reasons.append("creates urgency")
        flags.append("Urgency detected")

    if "₹" in text_lower or "fee" in text_lower:
        reasons.append("asks for money")
        flags.append("Financial request")

    if "http" in text_lower:
        reasons.append("contains suspicious link")
        flags.append("Suspicious URL")

    if "otp" in text_lower:
        reasons.append("involves OTP")
        flags.append("OTP risk")

    if not reasons:
        reasons.append("matches known scam patterns")

    explanation = f"""
### 🧠 AI Reasoning
This message looks like a **{category.upper()} scam** because it {", ".join(reasons)}.

### 🚨 Red Flags
""" + "\n".join([f"- {f}" for f in flags]) + """

### 🛡️ Advice
- Do not click links
- Do not share personal data
- Verify with official source
"""

    return explanation


# =========================
# 🛡️ Safe Context Check
# =========================
def is_safe_context(text):
    text_lower = text.lower()

    safe_patterns = ["contact", "resume", "cv", "linkedin", "email", "mobile", "skills", "profile"]
    danger_patterns = ["otp", "password", "upi", "bank", "blocked", "suspend", "fee"]

    safe_matches = sum(1 for word in safe_patterns if word in text_lower)
    danger_matches = sum(1 for word in danger_patterns if word in text_lower)

    # Safe ONLY if safe words exist AND zero danger words
    return safe_matches >= 2 and danger_matches == 0


# =========================
# 🤖 MAIN FUNCTION
# =========================
def agent_decision(user_input):

    if not user_input:
        return "⚠️ No input provided."

    # 1. Check Safe Context FIRST to prevent bypass
    if is_safe_context(user_input):
        return """
🟢 Likely Safe Content

This appears to be normal informational content (e.g., resume, contact details).
**Confidence:** Low risk
No scam pattern detected in context.
"""    

    # 2. Then check for Scam
    url = extract_url(user_input)
    category, confidence = detect_scam(user_input)

    # High confidence -> show result
    if confidence >= 50:
        explanation = generate_explanation(user_input, category)
        result = f"""
## ⚠️ Scam Detected ({category.upper()})

**Confidence:** {confidence}%

{explanation}
"""
        if url:
            result += "\n\n---\n\n### 🌐 URL Detected\n⚠️ This message contains a link. Be cautious."
        return result

    # Low confidence
    return f"""
🟢 Likely Safe

**Confidence:** {confidence}%

No strong scam signals detected.
"""
