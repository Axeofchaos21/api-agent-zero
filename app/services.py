from copy import deepcopy

from app.data import PLAYERS
from app.models import PlayerCreate, PlayerUpdate


class PlayerNotFoundError(Exception):
    pass


class PlayerAlreadyExistsError(Exception):
    pass


def list_players(min_trophies: int = 0):
    result = []

    for player in PLAYERS.values():

        if player["trophies"] >= min_trophies:

            result.append(
                {
                    "name": player["name"],
                    "trophies": player["trophies"],
                    "arena": player["arena"]
                }
            )

    return result


def get_player(player_name: str):

    if player_name not in PLAYERS:
        raise PlayerNotFoundError(player_name)

    player = PLAYERS[player_name]

    return {
        "name": player["name"],
        "trophies": player["trophies"],
        "arena": player["arena"]
    }


def get_player_deck(player_name: str):

    if player_name not in PLAYERS:
        raise PlayerNotFoundError(player_name)

    return {
        "player": player_name,
        "deck": deepcopy(
            PLAYERS[player_name]["deck"]
        )
    }


def create_player(player: PlayerCreate):

    if player.name in PLAYERS:
        raise PlayerAlreadyExistsError(player.name)

    PLAYERS[player.name] = {
        "name": player.name,
        "trophies": player.trophies,
        "arena": player.arena,
        "deck": list(player.deck)
    }

    return get_player(player.name)


def update_player(
    player_name: str,
    update: PlayerUpdate
):

    if player_name not in PLAYERS:
        raise PlayerNotFoundError(player_name)

    player = PLAYERS[player_name]

    if update.trophies is not None:
        player["trophies"] = update.trophies

    if update.arena is not None:
        player["arena"] = update.arena

    if update.deck is not None:
        player["deck"] = list(update.deck)

    return get_player(player_name)