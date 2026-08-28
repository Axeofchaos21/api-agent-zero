import json
import os

import httpx


API_BASE_URL = os.getenv(
    "PLAYER_API_BASE_URL",
    "http://127.0.0.1:8000"
)


TOOLS = [
    {
        "type": "function",
        "name": "get_player_info",
        "description": (
            "Get a Clash Royale player's current "
            "trophy count and arena from the player API."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "player_name": {
                    "type": "string",
                    "description": (
                        "Name of the player."
                    )
                }
            },
            "required": [
                "player_name"
            ],
            "additionalProperties": False
        },
        "strict": True
    },

    {
        "type": "function",
        "name": "get_player_deck",
        "description": (
            "Get the cards in a Clash Royale "
            "player's current deck from the player API."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "player_name": {
                    "type": "string",
                    "description": (
                        "Name of the player."
                    )
                }
            },
            "required": [
                "player_name"
            ],
            "additionalProperties": False
        },
        "strict": True
    }
]


def api_get_player_info(player_name: str):

    url = (
        f"{API_BASE_URL}/players/{player_name}"
    )

    try:

        response = httpx.get(
            url,
            timeout=5.0
        )

        try:
            body = response.json()

        except ValueError:
            body = {
                "message": response.text
            }

        return {
            "status_code": response.status_code,
            "body": body
        }

    except httpx.RequestError as exc:

        return {
            "status_code": 503,
            "body": {
                "detail": (
                    f"Player API unavailable: {exc}"
                )
            }
        }


def api_get_player_deck(player_name: str):

    url = (
        f"{API_BASE_URL}"
        f"/players/{player_name}/deck"
    )

    try:

        response = httpx.get(
            url,
            timeout=5.0
        )

        try:
            body = response.json()

        except ValueError:
            body = {
                "message": response.text
            }

        return {
            "status_code": response.status_code,
            "body": body
        }

    except httpx.RequestError as exc:

        return {
            "status_code": 503,
            "body": {
                "detail": (
                    f"Player API unavailable: {exc}"
                )
            }
        }


def execute_tool(
    tool_name: str,
    arguments_json: str
):

    arguments = json.loads(arguments_json)

    if tool_name == "get_player_info":

        result = api_get_player_info(
            arguments["player_name"]
        )

    elif tool_name == "get_player_deck":

        result = api_get_player_deck(
            arguments["player_name"]
        )

    else:

        result = {
            "status_code": 400,
            "body": {
                "detail": (
                    f"Unknown tool: {tool_name}"
                )
            }
        }

    return json.dumps(result)