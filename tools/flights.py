
from datetime import date


# Simulated flight offers.
# Prices are illustrative and not real market prices.

MOCK_FLIGHTS = {
    ("prague", "paris"): [
        {
            "airline": "Air France",
            "price": 145.0,
            "currency": "EUR",
            "duration": "1h 50m",
            "stops": 0
        },
        {
            "airline": "Ryanair",
            "price": 65.0,
            "currency": "EUR",
            "duration": "1h 45m",
            "stops": 0
        }
    ],
    ("prague", "rome"): [
        {
            "airline": "Wizz Air",
            "price": 85.0,
            "currency": "EUR",
            "duration": "1h 55m",
            "stops": 0
        },
        {
            "airline": "Smartwings",
            "price": 130.0,
            "currency": "EUR",
            "duration": "2h",
            "stops": 0
        }
    ],
    ("prague", "london"): [
        {
            "airline": "British Airways",
            "price": 170.0,
            "currency": "EUR",
            "duration": "2h 10m",
            "stops": 0
        },
        {
            "airline": "Ryanair",
            "price": 75.0,
            "currency": "EUR",
            "duration": "2h 15m",
            "stops": 0
        }
    ]
}


def search_flights(
    origin: str,
    destination: str,
    departure_date: str,
    return_date: str
) -> dict:
    """
    Searches simulated flight offers for a given route
    and travel date range.
    """

    if not origin or not origin.strip():
        raise ValueError("Origin cannot be empty.")

    if not destination or not destination.strip():
        raise ValueError("Destination cannot be empty.")

    if origin.strip().lower() == destination.strip().lower():
        raise ValueError("Origin and destination cannot be the same.")

    try:
        departure = date.fromisoformat(departure_date)
        return_day = date.fromisoformat(return_date)
    except (ValueError, TypeError):
        raise ValueError("Dates must use YYYY-MM-DD format.")

    if return_day < departure:
        raise ValueError("Return date cannot be before departure date.")

    route = (
        origin.strip().lower(),
        destination.strip().lower()
    )

    flights = MOCK_FLIGHTS.get(route)

    if not flights:
        return {
            "success": False,
            "error": f"No flight data available for {origin} to {destination}."
        }

    return {
        "success": True,
        "origin": origin,
        "destination": destination,
        "departure_date": departure.isoformat(),
        "return_date": return_day.isoformat(),
        "flights": flights,
        "source": "mock",
        "is_real_price": False
    }
