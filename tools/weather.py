
from datetime import date, timedelta


# Mock weather data for supported destinations.
# These values are simulated, not real forecasts.

MOCK_WEATHER = {
    "prague": {
        "condition": "Partly cloudy",
        "temperature": 7,
        "rain_probability": 20
    },
    "paris": {
        "condition": "Cloudy",
        "temperature": 11,
        "rain_probability": 35
    },
    "rome": {
        "condition": "Sunny",
        "temperature": 15,
        "rain_probability": 5
    },
    "london": {
        "condition": "Light rain",
        "temperature": 9,
        "rain_probability": 65
    },
    "berlin": {
        "condition": "Overcast",
        "temperature": 6,
        "rain_probability": 30
    },
    "vienna": {
        "condition": "Partly cloudy",
        "temperature": 8,
        "rain_probability": 15
    }
}


def get_weather(
    destination: str,
    start_date: str,
    end_date: str
) -> dict:
    """
    Returns mock weather information for a destination
    and travel date range.
    """

    if not destination or not destination.strip():
        raise ValueError("Destination cannot be empty.")

    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
    except (ValueError, TypeError):
        raise ValueError("Dates must use YYYY-MM-DD format.")

    if end < start:
        raise ValueError("End date cannot be before start date.")

    if (end - start).days > 13:
        raise ValueError("Maximum supported trip duration is 14 days.")

    city = destination.strip().lower()

    if city not in MOCK_WEATHER:
        return {
            "success": False,
            "error": f"No mock weather data available for {destination}."
        }

    weather = MOCK_WEATHER[city]

    daily_forecast = []
    current_date = start

    while current_date <= end:
        daily_forecast.append({
            "date": current_date.isoformat(),
            **weather
        })

        current_date += timedelta(days=1)

    return {
        "success": True,
        "destination": destination,
        "forecast": daily_forecast,
        "source": "mock",
        "is_real_forecast": False
    }
