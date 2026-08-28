from copy import deepcopy

import pytest

from fastapi.testclient import TestClient

from app.data import PLAYERS
from app.main import app


client = TestClient(app)


@pytest.fixture(autouse=True)
def restore_players():

    original = deepcopy(PLAYERS)

    yield

    PLAYERS.clear()
    PLAYERS.update(original)


def test_health():

    response = client.get(
        "/health"
    )

    assert response.status_code == 200

    assert response.json() == {
        "status": "ok"
    }


def test_get_existing_player():

    response = client.get(
        "/players/Atlas"
    )

    assert response.status_code == 200

    assert response.json() == {
        "name": "Atlas",
        "trophies": 7421,
        "arena": "Arena 20"
    }


def test_get_missing_player():

    response = client.get(
        "/players/Unknown"
    )

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Player not found"
    }


def test_filter_players():

    response = client.get(
        "/players",
        params={
            "min_trophies": 7000
        }
    )

    assert response.status_code == 200

    names = [
        player["name"]
        for player in response.json()
    ]

    assert "Atlas" in names
    assert "Ordos" not in names


def test_create_player():

    response = client.post(
        "/players",
        json={
            "name": "Nova",
            "trophies": 7000,
            "arena": "Arena 19",
            "deck": [
                "Knight",
                "Archers"
            ]
        }
    )

    assert response.status_code == 201

    assert response.json() == {
        "name": "Nova",
        "trophies": 7000,
        "arena": "Arena 19"
    }


def test_duplicate_player():

    response = client.post(
        "/players",
        json={
            "name": "Atlas",
            "trophies": 5000,
            "arena": "Arena 10"
        }
    )

    assert response.status_code == 409


def test_negative_trophies_rejected():

    response = client.post(
        "/players",
        json={
            "name": "BadPlayer",
            "trophies": -100,
            "arena": "Arena 1"
        }
    )

    assert response.status_code == 422


def test_update_player():

    response = client.patch(
        "/players/Atlas",
        json={
            "trophies": 7600
        }
    )

    assert response.status_code == 200

    assert (
        response.json()["trophies"]
        == 7600
    )


def test_get_player_deck():

    response = client.get(
        "/players/Atlas/deck"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["player"] == "Atlas"

    assert "Hog Rider" in data["deck"]


def test_coach_endpoint(
    monkeypatch
):

    def fake_agent(
        question,
        player=None
    ):

        return (
            "Atlas has 7,421 trophies."
        )


    monkeypatch.setattr(
        "app.main.run_agent",
        fake_agent
    )


    response = client.post(
        "/coach",
        json={
            "player": "Atlas",
            "question":
                "How many trophies do I have?"
        }
    )


    assert response.status_code == 200

    assert response.json() == {
        "answer":
            "Atlas has 7,421 trophies."
    }
