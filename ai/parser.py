import json
import re

def extract_json(text: str):
    """
    Safely extracts JSON from LLM output
    """

    try:
        return json.loads(text)
    except:
        pass

    # fallback: regex JSON block
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except:
            return None

    return None


def validate_itinerary(data):
    """
    Ensures required structure exists
    """

    required_keys = ["destination", "days"]

    if not data:
        return False

    return all(k in data for k in required_keys)