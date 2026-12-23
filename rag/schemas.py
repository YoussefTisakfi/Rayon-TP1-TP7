from pydantic import BaseModel, ConfigDict, Field


class Selection(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    choix: int = Field(ge=0, le=8)


class Citation(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    source: str = Field(min_length=1)
    extrait: str = Field(min_length=5)


class RagAnswer(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    reponse: str = Field(min_length=1)
    citations: list[Citation]
    abstention: bool
