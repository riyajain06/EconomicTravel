import json

def build_prompt(user_data, recommendations):

    return f"""
You are an AI Travel Planner.

USER DATA:
{json.dumps(user_data, indent=2)}

RECOMMENDED DESTINATIONS:
{json.dumps(recommendations, indent=2)}

Generate a travel itinerary in JSON format only.

Required JSON structure:

{{
  "destination": "",
  "summary": "",
  "budget_breakdown": {{
      "stay": "",
      "food": "",
      "transport": "",
      "activities": ""
  }},
  "days": [
      {{
          "day": 1,
          "morning": "",
          "afternoon": "",
          "evening": "",
          "food": "",
          "stay": "",
          "cost": ""
      }}
  ]
}}

Return ONLY valid JSON.
"""