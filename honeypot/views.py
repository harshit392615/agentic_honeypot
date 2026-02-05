import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

from .state import get_session
from .llm_detector import llm_detect_scam
from .agent import agent_reply
from .llm_extractor import llm_extract
from .callback import send_final_callback

@csrf_exempt
def honeypot_api(request):
    if request.headers.get("x-api-key") != settings.INTERNAL_API_KEY:
        return JsonResponse({"error": "unauthorized"}, status=401)

    body = json.loads(request.body)
    session_id = body["sessionId"]
    text = body["message"]["text"]

    session = get_session(session_id)
    session["messages"].append(text)

    if not session["scamDetected"]:
        result = llm_detect_scam(text)
        session["scamDetected"] = result["isScam"]
        session["confidence"] = result["confidence"]

    reply = agent_reply("\n".join(session["messages"]))
    session["messages"].append(reply)

    if session["scamDetected"]:
        session["intelligence"] = llm_extract("\n".join(session["messages"]))

    if (
        session["scamDetected"]
        and session["confidence"] > 0.7
        and not session["completed"]
        and (
            session["intelligence"]["upiIds"]
            or session["intelligence"]["phishingLinks"]
        )
    ):
        send_final_callback(session_id, session)
        session["completed"] = True

    return JsonResponse({"status": "success", "reply": reply})
