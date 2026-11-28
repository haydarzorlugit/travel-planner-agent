
from datetime import date, datetime, timedelta


def create_daily_plan(
    destination: str,
    start_date: str,
    end_date: str,
    attractions: list[dict],
    pace: str = "moderate",
    budget: float | None = None
) -> dict:
    """
    Creates a daily itinerary from available attractions.

    Pace:
    - relaxed: 2 attractions per day
    - moderate: 3 attractions per day
    - fast: 4 attractions per day

    If a budget is provided, attractions are selected
    without exceeding the activity budget.
    """

    if not destination or not destination.strip():
        raise ValueError("Destination cannot be empty.")

    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
    except ValueError:
        raise ValueError("Dates must use YYYY-MM-DD format.")

    if end < start:
        raise ValueError("End date cannot be before start date.")

    if pace not in ["relaxed", "moderate", "fast"]:
        raise ValueError("Pace must be relaxed, moderate, or fast.")

    if not isinstance(attractions, list):
        raise ValueError("Attractions must be provided as a list.")

    if budget is not None and budget < 0:
        raise ValueError("Budget cannot be negative.")

    attractions_per_day = {
        "relaxed": 2,
        "moderate": 3,
        "fast": 4
    }

    daily_limit = attractions_per_day[pace]

    # Validate attraction prices.
    for attraction in attractions:
        price = attraction.get("price", 0)

        if price < 0:
            raise ValueError("Attraction prices cannot be negative.")

    # Prioritize free and cheaper attractions when a budget exists.
    if budget is not None:
        attractions = sorted(
            attractions,
            key=lambda attraction: attraction.get("price", 0)
        )

    selected_attractions = []
    excluded_by_budget = []
    remaining_budget = budget

    for attraction in attractions:

        price = attraction.get("price", 0)

        if budget is None or price <= remaining_budget:

            selected_attractions.append(attraction)

            if remaining_budget is not None:
                remaining_budget -= price

        else:
            excluded_by_budget.append(attraction)

    daily_itinerary = []
    attraction_index = 0
    current_date = start
    total_activity_cost = 0.0

    while current_date <= end:

        daily_activities = []
        current_time = datetime.strptime("09:00", "%H:%M")

        for _ in range(daily_limit):

            if attraction_index >= len(selected_attractions):
                break

            attraction = selected_attractions[attraction_index]

            duration = attraction.get("duration_hours", 1)

            if duration <= 0:
                raise ValueError(
                    "Attraction duration must be positive."
                )

            price = attraction.get("price", 0)

            activity = {
                "time": current_time.strftime("%H:%M"),
                "name": attraction["name"],
                "location": destination,
                "description": attraction.get("description", ""),
                "estimated_cost": price,
                "category": "attraction",
                "booking_required": False
            }

            daily_activities.append(activity)

            total_activity_cost += price

            # Add attraction duration and a one-hour break.
            current_time += timedelta(hours=duration + 1)

            attraction_index += 1

        daily_itinerary.append({
            "date": current_date.isoformat(),
            "theme": f"Exploring {destination}",
            "activities": daily_activities
        })

        current_date += timedelta(days=1)

    # Attractions not scheduled because of daily limits.
    remaining_attractions = (
        len(selected_attractions) - attraction_index
    )

    return {
        "success": True,
        "destination": destination,
        "daily_itinerary": daily_itinerary,
        "scheduled_attractions": attraction_index,
        "remaining_attractions": remaining_attractions,
        "excluded_by_budget": excluded_by_budget,
        "budget": budget,
        "total_activity_cost": round(total_activity_cost, 2),
        "remaining_activity_budget": (
            round(budget - total_activity_cost, 2)
            if budget is not None else None
        ),
        "activity_budget_respected": (
            total_activity_cost <= budget
            if budget is not None else None
        ),
        "pace": pace
    }
