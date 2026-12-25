
from pydantic import BaseModel, Field
from typing import Literal


class EmailAnalysis(BaseModel):

    category: Literal[
        "Work",
        "Personal",
        "Education",
        "Finance",
        "Marketing",
        "Other"
    ] = Field(description="Main email category")

    priority: Literal[
        "Low",
        "Medium",
        "High"
    ] = Field(description="Email urgency")

    intent: str = Field(
        description="What the sender wants to communicate or achieve"
    )

    deadline: str = Field(
        description="Deadline mentioned, or Not specified"
    )

    action_items: list[str] = Field(
        description="Tasks that the recipient needs to perform"
    )

    sentiment: Literal[
        "Positive",
        "Neutral",
        "Negative",
        "Mixed"
    ] = Field(description="Overall email sentiment")

    key_points: list[str] = Field(
        description="Most important information"
    )
