import re

SUSPICIOUS_KEYWORDS = [
    "urgent", "blocked", "verify", "pay", "payment",
    "upi", "kyc", "click", "offer", "shortlisted"
]

URL_PATTERN = re.compile(r"http[s]?://")

def check_rules(text):
    reasons = []
    score = 0
    highlights = []

    text_lower = text.lower()

    for word in SUSPICIOUS_KEYWORDS:
        if word in text_lower:
            score += 8
            reasons.append(f"Suspicious keyword detected: '{word}'")
            highlights.append(word)

    if URL_PATTERN.search(text):
        score += 20
        reasons.append("Message contains a URL")

    if "₹" in text or "rs" in text_lower:
        score += 15
        reasons.append("Payment-related symbol detected")

    if "otp" in text_lower:
        score += 10
        reasons.append("OTP-related message")

    return score, reasons, highlights
