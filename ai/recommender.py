import pandas as pd

trip_data = pd.read_csv("data/trip_costs.csv")

def recommend_destinations(
    budget,
    destination_type
):

    filtered = trip_data[
        (trip_data["type"] == destination_type)
        &
        (trip_data["avg_cost"] <= budget)
    ]

    return filtered.head(3).to_dict(
        orient="records"
    )