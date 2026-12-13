
from typing import Literal
from pydantic import BaseModel, Field


class CopywritingRequest(BaseModel):

    text: str = Field(
        min_length=1,
        max_length=5000,
        description="The original text to transform"
    )

    tone: Literal[
        "professional",
        "casual",
        "playful",
        "persuasive",
        "friendly",
        "witty",
        "formal",
        "emotional",
        "luxury",
        "minimalist"
    ]

    platform: Literal[
        "instagram",
        "linkedin",
        "x",
        "facebook",
        "email"
    ]

    length: Literal[
        "short",
        "medium",
        "long"
    ]
