
import os

from dotenv import load_dotenv
from google import genai

from tools.weather import get_weather
from tools.flights import search_flights
from tools.hotels import search_hotels
from tools.attractions import search_attractions
from tools.planner import create_daily_plan

from agent.loop import run_agent_loop


# 1. Environment Configuration
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY or API_KEY == "your_api_key_here":
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")


# 2. Gemini Client
client = genai.Client(api_key=API_KEY)


# 3. Daily Itinerary Tool
def plan_daily_itinerary(
    destination: str,
    start_date: str,
    end_date: str,
    pace: str = "moderate",
    budget: float | None = None
) -> dict:

    attraction_result = search_attractions(destination)

    if not attraction_result["success"]:
        return attraction_result

    return create_daily_plan(
        destination=destination,
        start_date=start_date,
        end_date=end_date,
        attractions=attraction_result["attractions"],
        pace=pace,
        budget=budget
    )


# 4. Available Tools
AVAILABLE_TOOLS = [
    get_weather,
    search_flights,
    search_hotels,
    search_attractions,
    plan_daily_itinerary
]


# 5. System Instructions
SYSTEM_INSTRUCTION = """
You are a helpful Travel Planner Agent.

Your task is to help users plan trips.

Available tools:
- get_weather
- search_flights
- search_hotels
- search_attractions
- plan_daily_itinerary

Instructions:

1. Understand the user's travel request.
2. Use relevant tools when necessary.
3. Never invent tool results, prices, or weather information.
4. Clearly explain that tool data is simulated (mock data).
5. If a tool does not support a destination,
   explain that data is unavailable.
6. Present itineraries in a clear daily format.
7. Respect the user's stated budget and preferences.
8. Never claim that bookings have been made.
9. If essential travel information is missing,
   ask the user for clarification.
10. When a user requests filtered attractions,
    preserve the requested filter in the tool call.
11. Do not perform an additional unfiltered search
    after receiving filtered attraction results,
    unless the user explicitly requests all attractions.
12. Present only the results returned by the relevant
    filtered tool call.
13. Never invent an origin city, airport, travel date,
    budget, or other missing travel information.
14. Before calling search_flights, verify that the
    user explicitly provided the origin city or airport.
    If missing, ask the user.
15. If the user provides an activity budget, pass it
    to plan_daily_itinerary as the budget parameter.
16. Respect the activity budget. Do not schedule
    attractions that exceed the remaining budget.
17. Clearly distinguish activity costs from total
    trip costs, including flights and accommodation.
18. Never claim that the total trip is within budget
    unless all relevant costs have been accounted for.
19. If the requested budget cannot cover the trip,
    clearly explain the limitation.
"""


# 6. Run Agent
def run_agent(user_request: str) -> dict:

    return run_agent_loop(
        client=client,
        model_name=MODEL_NAME,
        user_request=user_request,
        system_instruction=SYSTEM_INSTRUCTION,
        available_tools=AVAILABLE_TOOLS,
        max_iterations=5
    )


# 7. Direct Execution Test
if __name__ == "__main__":

    test_request = (
        "Find tourist attractions in Prague. "
        "Use the search_attractions tool and list "
        "the results with their prices."
    )

    result = run_agent(test_request)

    print("\nTRAVEL PLANNER AGENT RESPONSE")
    print("=" * 40)

    if result["success"]:
        print(result["response"])

        print("\nAGENT EXECUTION DETAILS")
        print("=" * 40)
        print("Iterations:", result["iterations"])
        print("Tool calls:", len(result["tool_calls"]))

        for call in result["tool_calls"]:
            print("-", call["tool"], call["arguments"])

    else:
        print("Agent failed:", result["error"])

