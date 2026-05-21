from ai.recommender import recommend_destinations
from ai.prompts import build_prompt
from ai.llm_service import generate

def generate_ai_trip(user_data):

    recommendations = recommend_destinations(
        user_data["budget"],
        user_data["destination_type"]
    )

    prompt = build_prompt(
        user_data,
        recommendations
    )

    response = generate(prompt)

    return response