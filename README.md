# Travel Planner Agent

An AI-powered travel planning assistant built with Python and Google's Gemini API.

The agent helps users plan trips by searching for weather information, flights, hotels, and tourist attractions. It can also generate a daily itinerary based on travel dates, preferences, pace, and budget.

## Features

- Weather information for supported destinations.
- Flight search using mock data.
- Hotel search using mock data.
- Tourist attraction search with category and price filters.
- Daily itinerary generation.
- Budget-aware attraction selection.
- Travel date validation.
- Tool calling through the Gemini API.
- JSON execution traces for agent runs.

## Project Structure

```text
travel-planner-agent/
├── agent/
│   ├── agent.py
│   ├── loop.py
│   └── schemas.py
├── tools/
│   ├── weather.py
│   ├── flights.py
│   ├── hotels.py
│   ├── attractions.py
│   └── planner.py
├── traces/
├── .env
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- Google Gemini API key

## Installation

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
cd travel-planner-agent
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root.

Add your Gemini API configuration:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your own API key.

Never commit your `.env` file or share your API key.

## Usage

Run the application:

```bash
python main.py
```

Enter a travel request when prompted.

Example:

```text
Plan a 3-day trip to Prague from 2026-12-10 to 2026-12-12.
I prefer a relaxed pace and sightseeing.
```

## Mock Data Notice

Flight, hotel, weather, and attraction information is provided through mock datasets.

The application does not make real bookings or guarantee live prices or availability.

## Execution Traces

Agent executions are saved as JSON files in the `traces/` directory.

These traces record information such as:

- User requests
- Tool calls and arguments
- Tool results
- Agent responses
- Execution iterations

## Technologies

- Python
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- python-dotenv