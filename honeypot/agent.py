import requests
from django.conf import settings

def agent_reply(conversation):
    prompt = f"""
You are a normal Indian user.
You are unaware this is a scam.
Respond casually and naturally.
Ask short questions.
Never accuse.

Conversation:
{conversation}

Reply with ONE sentence only.
"""

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    params = {"key": settings.GEMINI_API_KEY}

    r = requests.post(url, json=payload, params=params, timeout=10)
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]
