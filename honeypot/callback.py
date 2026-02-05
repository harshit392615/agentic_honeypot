import requests
from django.conf import settings

def send_final_callback(session_id, session):
    payload = {
        "sessionId": session_id,
        "scamDetected": True,
        "totalMessagesExchanged": len(session["messages"]),
        "extractedIntelligence": session["intelligence"],
        "agentNotes": "Scammer used urgency and payment redirection"
    }

    print(payload)
    requests.post(settings.GUVI_CALLBACK_URL, json=payload, timeout=5)
