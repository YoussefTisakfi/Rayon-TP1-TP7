from typing import Literal

from pydantic import BaseModel, Field, field_validator

Label = Literal["POSITIVE", "NEGATIVE", "INDETERMINE"]


class Avis(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def nettoyer(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Écrire au moins un caractère visible")
        return v.strip()


class PredictResponse(BaseModel):
    label: Label = Field(
        description="POSITIVE, NEGATIVE ou INDETERMINE si une relecture est nécessaire"
    )
    score: float = Field(ge=0, le=1)
