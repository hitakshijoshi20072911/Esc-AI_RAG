from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator

InjectType = Literal["INTREP", "SITREP", "CASREP", "MEDIA"]


class GenerateRequest(BaseModel):
    scenario: str = Field(min_length=20, max_length=8_000)
    inject_type: InjectType
    top_k_doctrine: int = Field(default=3, ge=1, le=5)
    temperature: float = Field(default=0.2, ge=0.0, le=0.5)

    @field_validator("scenario")
    @classmethod
    def scenario_must_contain_text(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 20:
            raise ValueError("Scenario must contain at least 20 non-whitespace characters")
        return cleaned


class FeedbackRequest(BaseModel):
    run_id: str = Field(min_length=1, max_length=64)
    rating: Literal["up", "down"]
    comment: str = Field(default="", max_length=2_000)


class RetrievalRequest(BaseModel):
    query: str = Field(min_length=3, max_length=2_000)
    inject_type: InjectType
    top_k: int = Field(default=3, ge=1, le=10)
