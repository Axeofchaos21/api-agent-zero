from fastapi import (
    FastAPI,
    HTTPException,
    Query,
    status
)

from app.agent import AgentError, run_agent

from app.models import (
    CoachRequest,
    CoachResponse,
    DeckResponse,
    PlayerCreate,
    PlayerResponse,
    PlayerUpdate
)

from app.services import (
    PlayerAlreadyExistsError,
    PlayerNotFoundError,
    create_player,
    get_player,
    get_player_deck,
    list_players,
    update_player
)


app = FastAPI(
    title="Autonomous Analytics Agent API",
    description=(
        "REST API and OpenAI-powered agent "
        "for Clash Royale player analytics."
    ),
    version="1.0.0"
)


@app.get(
    "/health",
    tags=["System"]
)
def health():

    return {
        "status": "ok"
    }


@app.get(
    "/players",
    response_model=list[PlayerResponse],
    tags=["Players"]
)
def read_players(
    min_trophies: int = Query(
        default=0,
        ge=0
    )
):

    return list_players(
        min_trophies=min_trophies
    )


@app.get(
    "/players/{player_name}",
    response_model=PlayerResponse,
    tags=["Players"]
)
def read_player(player_name: str):

    try:

        return get_player(player_name)

    except PlayerNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )


@app.post(
    "/players",
    response_model=PlayerResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Players"]
)
def add_player(player: PlayerCreate):

    try:

        return create_player(player)

    except PlayerAlreadyExistsError:

        raise HTTPException(
            status_code=409,
            detail="Player already exists"
        )


@app.patch(
    "/players/{player_name}",
    response_model=PlayerResponse,
    tags=["Players"]
)
def edit_player(
    player_name: str,
    update: PlayerUpdate
):

    try:

        return update_player(
            player_name,
            update
        )

    except PlayerNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )


@app.get(
    "/players/{player_name}/deck",
    response_model=DeckResponse,
    tags=["Players"]
)
def read_player_deck(player_name: str):

    try:

        return get_player_deck(
            player_name
        )

    except PlayerNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )


@app.post(
    "/coach",
    response_model=CoachResponse,
    tags=["AI Agent"]
)
def coach(request: CoachRequest):

    try:

        answer = run_agent(
            question=request.question,
            player=request.player
        )

    except AgentError as exc:

        raise HTTPException(
            status_code=502,
            detail=str(exc)
        )

    return {
        "answer": answer
    }