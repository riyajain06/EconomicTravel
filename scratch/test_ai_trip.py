from services.ai_trip_service import generate_ai_trip

def test_trip_generation():

    user_data = {
        "budget": 15000,
        "days": 2,
        "destination_type": "Hill Station"
    }

    result = generate_ai_trip(user_data)

    assert result is not None