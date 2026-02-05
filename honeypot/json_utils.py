import json
import re

def safe_json_extract(text):
    """
    Extract first JSON object from LLM output safely
    """
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    match = re.search(r"\{[\s\S]*\}", text)
    if not match:
        raise ValueError("No JSON found in LLM response")

    return json.loads(match.group())
