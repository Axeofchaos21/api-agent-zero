from pydantic import BaseModel, Field


class PlayerCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=30
    )

    trophies: int = Field(
        ge=0
    )

    arena: str = Field(
        min_length=1,
        max_length=50
    )

    deck: list[str] = Field(
        default_factory=list
    )


class PlayerUpdate(BaseModel):
    trophies: int | None = Field(
        default=None,
        ge=0
    )

    arena: str | None = Field(
        default=None,
        min_length=1,
        max_length=50
    )

    deck: list[str] | None = None


class PlayerResponse(BaseModel):
    name: str
    trophies: int
    arena: str


class DeckResponse(BaseModel):
    player: str
    deck: list[str]


class CoachRequest(BaseModel):
    player: str | None = Field(
        default=None,
        max_length=30
    )

    question: str = Field(
        min_length=1,
        max_length=1000
    )


class CoachResponse(BaseModel):
    answer: str