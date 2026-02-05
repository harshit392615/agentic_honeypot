SCAM_KEYWORDS = [
    "account blocked", "verify", "urgent",
    "upi", "bank", "suspended", "click link"
]

def detect_scam(text):
    text = text.lower()
    return any(word in text for word in SCAM_KEYWORDS)
