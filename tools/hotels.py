
from datetime import date


# Simulated hotel offers.
# Prices are illustrative and not real booking prices.

MOCK_HOTELS = {
    "prague": [
        {
            "name": "Hotel Prague Central",
            "price_per_night": 75.0,
            "currency": "EUR",
            "rating": 4.2,
            "location": "City Center"
        },
        {
            "name": "Grand Prague Hotel",
            "price_per_night": 120.0,
            "currency": "EUR",
            "rating": 4.7,
            "location": "Old Town"
        },
        {
            "name": "Budget Stay Prague",
            "price_per_night": 45.0,
            "currency": "EUR",
            "rating": 3.8,
            "location": "Near Main Station"
        }
    ],
    "paris": [
        {
            "name": "Hotel Paris Central",
            "price_per_night": 110.0,
            "currency": "EUR",
            "rating": 4.3,
            "location": "City Center"
        },
        {
            "name": "Le Grand Paris",
            "price_per_night": 160.0,
            "currency": "EUR",
            "rating": 4.8,
            "location": "Near Eiffel Tower"
        }
    ],
    "rome": [
        {
            "name": "Roma Comfort Hotel",
            "price_per_night": 85.0,
            "currency": "EUR",
            "rating": 4.1,
            "location": "City Center"
        },
        {
            "name": "Grand Roma",
            "price_per_night": 135.0,
            "currency": "EUR",
            "rating": 4.6,
            "location": "Historic Center"
        }
    ]
}


def search_hotels(
    destination: str,
    check_in: str,
    check_out: str
) -> dict:
    """
    Searches simulated hotels and calculates
    the total accommodation cost.
    """

    if not destination or not destination.strip():
        raise ValueError("Destination cannot be empty.")

    try:
        arrival = date.fromisoformat(check_in)
        departure = date.fromisoformat(check_out)
    except (ValueError, TypeError):
        raise ValueError("Dates must use YYYY-MM-DD format.")

    if departure <= arrival:
        raise ValueError("Check-out must be after check-in.")

    nights = (departure - arrival).days

    if nights > 30:
        raise ValueError("Maximum supported stay is 30 nights.")

    city = destination.strip().lower()

    hotels = MOCK_HOTELS.get(city)

    if not hotels:
        return {
            "success": False,
            "error": f"No hotel data available for {destination}."
        }

    results = []

    for hotel in hotels:
        total_price = hotel["price_per_night"] * nights

        results.append({
            **hotel,
            "nights": nights,
            "total_price": round(total_price, 2)
        })

    results.sort(key=lambda hotel: hotel["total_price"])

    return {
        "success": True,
        "destination": destination,
        "check_in": arrival.isoformat(),
        "check_out": departure.isoformat(),
        "nights": nights,
        "hotels": results,
        "source": "mock",
        "is_real_price": False
    }
