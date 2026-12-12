from typing import Literal

from pydantic import BaseModel, ConfigDict, field_validator


class Task(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int | None = None
    text: str
    status: Literal["pending", "doing", "complete"] = "pending"

    @field_validator("text")
    @classmethod
    def validate_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("text must not be empty")
        return value
