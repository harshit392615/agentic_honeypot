import requests
from django.conf import settings
from .json_utils import safe_json_extract

def llm_extract(conversation):
    prompt = f"""
Extract scam intelligence.

Return STRICT JSON only:
{{
 "bankAccounts": [],
 "upiIds": [],
 "phishingLinks": [],
 "phoneNumbers": [],
 "suspiciousKeywords": []
}}

Conversation:
{conversation}
"""

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    params = {"key": settings.GEMINI_API_KEY}

    r = requests.post(url, json=payload, params=params, timeout=10)
    r.raise_for_status()

    raw = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    return safe_json_extract(raw)
