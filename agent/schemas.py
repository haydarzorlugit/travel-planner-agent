
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, model_validator


# -----------------------------------------
# USER INPUT
# -----------------------------------------

class TripRequest(BaseModel):
    destination: str = Field(
        min_length=2,
        description="Travel destination"
    )

    start_date: date
    end_date: date

    budget: float = Field(
        gt=0,
        description="Total travel budget"
    )

    currency: str = Field(default="EUR")

    pace: Literal["relaxed", "moderate", "fast"] = "moderate"

    interests: list[str] = Field(default_factory=list)

    dietary_preferences: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_dates(self):
        if self.end_date < self.start_date:
            raise ValueError("End date cannot be before start date")

        return self


# -----------------------------------------
# ITINERARY ACTIVITIES
# -----------------------------------------

class Activity(BaseModel):
    time: str
    name: str
    location: str
    description: str

    estimated_cost: float = Field(ge=0)

    category: Literal[
        "attraction",
        "food",
        "transport",
        "other"
    ]

    booking_required: bool = False


# -----------------------------------------
# DAILY ITINERARY
# -----------------------------------------

class DailyPlan(BaseModel):
    date: date
    theme: str
    activities: list[Activity] = Field(default_factory=list)


# -----------------------------------------
# COST BREAKDOWN
# -----------------------------------------

class CostBreakdown(BaseModel):
    flights: float = Field(default=0, ge=0)
    accommodation: float = Field(default=0, ge=0)
    food: float = Field(default=0, ge=0)
    transport: float = Field(default=0, ge=0)
    attractions: float = Field(default=0, ge=0)
    other: float = Field(default=0, ge=0)

    total: float = Field(ge=0)


# -----------------------------------------
# FINAL AGENT OUTPUT
# -----------------------------------------

class TravelPlan(BaseModel):
    destination: str
    start_date: date
    end_date: date

    budget: float
    currency: str

    daily_itinerary: list[DailyPlan]

    cost_breakdown: CostBreakdown

    budget_respected: bool

    notes: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_budget(self):
        if self.budget_respected != (
            self.cost_breakdown.total <= self.budget
        ):
            raise ValueError(
                "budget_respected must match the estimated total cost"
            )

        return self
