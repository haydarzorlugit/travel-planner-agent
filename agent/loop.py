
import re

from google.genai import types


def run_agent_loop(
    client,
    model_name: str,
    user_request: str,
    system_instruction: str,
    available_tools: list,
    max_iterations: int = 5
) -> dict:
    """
    Runs a multi-step Gemini agent loop.

    The model can request tools, receive their results,
    and continue until it generates a final response.
    """

    if not user_request or not user_request.strip():
        raise ValueError("User request cannot be empty.")

    if max_iterations < 1:
        raise ValueError("max_iterations must be at least 1.")

    tool_map = {
        tool.__name__: tool
        for tool in available_tools
    }

    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=user_request)
            ]
        )
    ]

    tool_calls = []

    request_lower = user_request.lower()

    # Detect explicit attraction filters.
    attraction_filter_requested = any(
        keyword in request_lower
        for keyword in [
            "museum",
            "museums",
            "history",
            "historical",
            "sightseeing",
            "culture",
            "cultural",
            "free attractions",
            "free activities",
            "free places",
            "under €",
            "under eur",
            "maximum price",
            "max price"
        ]
    )

    filtered_attractions_found = False

    # Extract dates explicitly provided by the user.
    user_dates = re.findall(
        r"\b\d{4}-\d{2}-\d{2}\b",
        user_request
    )

    def explicitly_provided(value):
        """
        Checks whether a tool argument was explicitly
        mentioned in the original user request.
        """
        if not value or not isinstance(value, str):
            return False

        return value.strip().casefold() in user_request.casefold()

    for iteration in range(1, max_iterations + 1):

        response = client.models.generate_content(
            model=model_name,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                tools=available_tools,
                automatic_function_calling=types.AutomaticFunctionCallingConfig(
                    disable=True
                )
            )
        )

        if not response.candidates:
            return {
                "success": False,
                "iterations": iteration,
                "tool_calls": tool_calls,
                "error": "Gemini returned no candidates."
            }

        model_content = response.candidates[0].content
        function_calls = response.function_calls or []

        if not function_calls:

            if not response.text:
                return {
                    "success": False,
                    "iterations": iteration,
                    "tool_calls": tool_calls,
                    "error": "Gemini returned an empty response."
                }

            return {
                "success": True,
                "iterations": iteration,
                "tool_calls": tool_calls,
                "response": response.text
            }

        contents.append(model_content)

        function_response_parts = []

        for function_call in function_calls:

            tool_name = function_call.name
            tool_args = dict(function_call.args or {})

            tool_function = tool_map.get(tool_name)

            if tool_function is None:

                tool_result = {
                    "success": False,
                    "error": f"Unknown tool: {tool_name}"
                }

            # Validate flight search information.
            elif tool_name == "search_flights":

                origin = tool_args.get("origin")
                destination = tool_args.get("destination")
                departure_date = tool_args.get("departure_date")
                return_date = tool_args.get("return_date")

                origin_provided = explicitly_provided(origin)
                destination_provided = explicitly_provided(destination)

                dates_provided = (
                    departure_date in user_dates
                    and return_date in user_dates
                    and departure_date != return_date
                )

                if not origin_provided:
                    tool_result = {
                        "success": False,
                        "error": (
                            "The user has not explicitly provided "
                            "a departure city or airport. Do not "
                            "invent an origin. Ask the user."
                        )
                    }

                elif not destination_provided:
                    tool_result = {
                        "success": False,
                        "error": (
                            "The destination was not explicitly "
                            "provided by the user. Ask for clarification."
                        )
                    }

                elif not dates_provided:
                    tool_result = {
                        "success": False,
                        "error": (
                            "The user has not explicitly provided "
                            "valid departure and return dates in "
                            "YYYY-MM-DD format. Ask the user."
                        )
                    }

                else:
                    try:
                        tool_result = tool_function(**tool_args)

                    except Exception as error:
                        tool_result = {
                            "success": False,
                            "error": str(error)
                        }

                    tool_calls.append({
                        "tool": tool_name,
                        "arguments": tool_args,
                        "result": tool_result
                    })

            # Validate hotel search dates.
            elif tool_name == "search_hotels":

                check_in = tool_args.get("check_in")
                check_out = tool_args.get("check_out")

                if (
                    len(user_dates) < 2
                    or check_in not in user_dates
                    or check_out not in user_dates
                    or check_in == check_out
                ):

                    tool_result = {
                        "success": False,
                        "error": (
                            "The user has not provided valid, explicit "
                            "check-in and check-out dates in YYYY-MM-DD "
                            "format. Do not invent dates. Ask the user "
                            "to provide both dates before searching."
                        )
                    }

                else:

                    try:
                        tool_result = tool_function(**tool_args)

                    except Exception as error:
                        tool_result = {
                            "success": False,
                            "error": str(error)
                        }

                    tool_calls.append({
                        "tool": tool_name,
                        "arguments": tool_args,
                        "result": tool_result
                    })

            # Preserve attraction filters.
            elif tool_name == "search_attractions":

                interests = tool_args.get("interests")
                max_price = tool_args.get("max_price")

                if (
                    attraction_filter_requested
                    and filtered_attractions_found
                    and not interests
                    and max_price is None
                ):

                    tool_result = {
                        "success": False,
                        "error": (
                            "A filtered attraction search has already "
                            "been completed successfully. Do not perform "
                            "another unfiltered search. Use the previous "
                            "filtered results to answer the user."
                        )
                    }

                else:

                    try:
                        tool_result = tool_function(**tool_args)

                    except Exception as error:
                        tool_result = {
                            "success": False,
                            "error": str(error)
                        }

                    tool_calls.append({
                        "tool": tool_name,
                        "arguments": tool_args,
                        "result": tool_result
                    })

                    if (
                        attraction_filter_requested
                        and (interests or max_price is not None)
                        and tool_result.get("success") is True
                    ):
                        filtered_attractions_found = True

            # Execute other tools.
            else:

                try:
                    tool_result = tool_function(**tool_args)

                except Exception as error:
                    tool_result = {
                        "success": False,
                        "error": str(error)
                    }

                tool_calls.append({
                    "tool": tool_name,
                    "arguments": tool_args,
                    "result": tool_result
                })

            function_response_parts.append(
                types.Part.from_function_response(
                    name=tool_name,
                    response={
                        "result": tool_result
                    }
                )
            )

        contents.append(
            types.Content(
                role="user",
                parts=function_response_parts
            )
        )

    return {
        "success": False,
        "iterations": max_iterations,
        "tool_calls": tool_calls,
        "error": "Maximum agent iterations reached."
    }


