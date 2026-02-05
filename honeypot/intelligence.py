import re

def extract_intelligence(text, intelligence):
    intelligence["upiIds"] += re.findall(r"\b[\w.-]+@upi\b", text)
    intelligence["phoneNumbers"] += re.findall(r"\+91\d{10}", text)
    intelligence["phishingLinks"] += re.findall(r"https?://\S+", text)

    keywords = ["urgent", "verify", "blocked", "suspended"]
    for k in keywords:
        if k in text.lower() and k not in intelligence["suspiciousKeywords"]:
            intelligence["suspiciousKeywords"].append(k)
