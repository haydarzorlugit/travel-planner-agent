
import json
from pathlib import Path
from datetime import datetime, timezone

from agent.agent import run_agent


# 1. Trace Directory
TRACE_DIR = Path(__file__).parent / "traces"


# 2. Save Successful Execution
def save_trace(user_request: str, result: dict) -> Path:
    TRACE_DIR.mkdir(parents=True, exist_ok=True)

    # Find the next available trace filename.
    run_number = 1

    while (TRACE_DIR / f"run_{run_number}.json").exists():
        run_number += 1

    trace_file = TRACE_DIR / f"run_{run_number}.json"

    trace_data = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_request": user_request,
        "success": result["success"],
        "iterations": result["iterations"],
        "tool_calls": result["tool_calls"],
        "final_response": result["response"]
    }

    with open(trace_file, "w", encoding="utf-8") as file:
        json.dump(
            trace_data,
            file,
            indent=4,
            ensure_ascii=False,
            default=str
        )

    return trace_file


# 3. Main Application
def main():
    print("=" * 50)
    print("       WELCOME TO TRAVEL PLANNER AGENT")
    print("=" * 50)

    print("\nI can help you plan your trip using:")
    print("- Weather information")
    print("- Flight searches")
    print("- Hotel searches")
    print("- Tourist attractions")
    print("- Daily travel itineraries")

    print("\nAll travel information is currently simulated (mock data).")

    while True:
        print("\n" + "-" * 50)

        user_request = input(
            "\nWhat would you like to plan?\n> "
        ).strip()

        if user_request.lower() in ["exit", "quit"]:
            print("\nThank you for using Travel Planner Agent!")
            break

        if not user_request:
            print("Please enter a travel request.")
            continue

        print("\nPlanning your trip...")
        print("-" * 50)

        try:
            result = run_agent(user_request)

            if result["success"]:
                print("\nTRAVEL PLANNER RESPONSE")
                print("=" * 50)
                print(result["response"])

                print("\nEXECUTION DETAILS")
                print("=" * 50)
                print("Iterations:", result["iterations"])
                print("Tool calls:", len(result["tool_calls"]))

                for call in result["tool_calls"]:
                    print(
                        f"- {call['tool']}: "
                        f"{call['arguments']}"
                    )

                # Save successful execution.
                trace_file = save_trace(user_request, result)

                print("\nTRACE SAVED")
                print(trace_file)

            else:
                print("\nAgent could not complete the request.")
                print("Error:", result["error"])

        except Exception as error:
            print("\nAn unexpected error occurred:")
            print(error)


if __name__ == "__main__":
    main()

