
# Simulated tourist attraction data.
# Prices are illustrative and not real ticket prices.

MOCK_ATTRACTIONS = {
    "prague": [
        {
            "name": "Prague Castle",
            "category": "history",
            "price": 18.0,
            "currency": "EUR",
            "duration_hours": 3,
            "description": "Explore the historic Prague Castle complex."
        },
        {
            "name": "Charles Bridge",
            "category": "sightseeing",
            "price": 0.0,
            "currency": "EUR",
            "duration_hours": 1,
            "description": "Walk across Prague's famous historic bridge."
        },
        {
            "name": "Old Town Square",
            "category": "culture",
            "price": 0.0,
            "currency": "EUR",
            "duration_hours": 2,
            "description": "Discover the historic square and Astronomical Clock."
        },
        {
            "name": "National Museum",
            "category": "museum",
            "price": 12.0,
            "currency": "EUR",
            "duration_hours": 2,
            "description": "Visit exhibitions about Czech history and culture."
        },
        {
            "name": "Petřín Tower",
            "category": "sightseeing",
            "price": 8.0,
            "currency": "EUR",
            "duration_hours": 2,
            "description": "Enjoy panoramic views of Prague."
        }
    ],
    "paris": [
        {
            "name": "Eiffel Tower",
            "category": "sightseeing",
            "price": 25.0,
            "currency": "EUR",
            "duration_hours": 2,
            "description": "Visit the iconic Eiffel Tower."
        },
        {
            "name": "Louvre Museum",
            "category": "museum",
            "price": 22.0,
            "currency": "EUR",
            "duration_hours": 3,
            "description": "Explore world-famous art collections."
        },
        {
            "name": "Notre-Dame Cathedral",
            "category": "history",
            "price": 0.0,
            "currency": "EUR",
            "duration_hours": 1,
            "description": "Discover the historic cathedral."
        }
    ],
    "rome": [
        {
            "name": "Colosseum",
            "category": "history",
            "price": 18.0,
            "currency": "EUR",
            "duration_hours": 2,
            "description": "Explore the ancient Roman amphitheatre."
        },
        {
            "name": "Vatican Museums",
            "category": "museum",
            "price": 20.0,
            "currency": "EUR",
            "duration_hours": 3,
            "description": "Discover historical art collections."
        },
        {
            "name": "Trevi Fountain",
            "category": "sightseeing",
            "price": 0.0,
            "currency": "EUR",
            "duration_hours": 1,
            "description": "Visit the famous Baroque fountain."
        }
    ]
}


def search_attractions(
    destination: str,
    interests: list[str] | None = None,
    max_price: float | None = None
) -> dict:
    """
    Searches simulated tourist attractions.

    Optional filters:
    - interests: attraction categories
    - max_price: maximum entrance fee
    """

    if not destination or not destination.strip():
        raise ValueError("Destination cannot be empty.")

    if max_price is not None and max_price < 0:
        raise ValueError("Maximum price cannot be negative.")

    city = destination.strip().lower()

    attractions = MOCK_ATTRACTIONS.get(city)

    if attractions is None:
        return {
            "success": False,
            "error": f"No attraction data available for {destination}."
        }

    results = attractions.copy()

    if interests:
        normalized_interests = {
            interest.strip().lower()
            for interest in interests
            if interest.strip()
        }

        results = [
            attraction
            for attraction in results
            if attraction["category"] in normalized_interests
        ]

    if max_price is not None:
        results = [
            attraction
            for attraction in results
            if attraction["price"] <= max_price
        ]

    results.sort(key=lambda attraction: attraction["price"])

    return {
        "success": True,
        "destination": destination,
        "total_found": len(results),
        "attractions": results,
        "source": "mock",
        "is_real_data": False
    }
