# Autonomous Analytics Agent & REST API Platform

A lightweight REST API and AI agent demonstrating API-driven
tool calling using FastAPI and the OpenAI Responses API.

The demonstration domain is Clash Royale player analytics.

## Features

- REST API built with FastAPI
- GET, POST, and PATCH endpoints
- Pydantic request and response schemas
- Input validation
- Query and path parameters
- HTTP error handling
- OpenAPI / Swagger documentation
- OpenAI Responses API integration
- Function/tool calling
- Multiple agent tools
- REST API calls from AI tools
- PyTest API testing
- Modular application architecture

## Architecture

```
User
 |
 v
POST /coach
 |
 v
OpenAI Agent
 |
 v
Tool Selection
 |
 +--------------------+
 |                    |
 v                    v
get_player_info   get_player_deck
 |                    |
 v                    v
REST API          REST API
 |                    |
 +---------+----------+
           |
           v
       Player Data
           |
           v
       OpenAI Model
           |
           v
       Final Answer
```

## API Endpoints

- GET /health

- GET /players

- GET /players?min_trophies=7000

- GET /players/{player_name}

- POST /players

- PATCH /players/{player_name}

- GET /players/{player_name}/deck

- POST /coach

## Installation

- Create a virtual environment if desired.

- Install dependencies:

    - pip install -r requirements.txt

- Set your OpenAI API key:

    - `export OPENAI_API_KEY="your_api_key_here"`

- Run the server:

    - `python3 -m uvicorn app.main:app --reload`

- Open Swagger documentation:

    - http://127.0.0.1:8000/docs

## Example

POST /coach

Request:

```
{
  "player": "Atlas",
  "question": "What is my deck and how many trophies do I have?"
}
```

The AI agent can call both the player-information
and player-deck API tools before generating its response.

## Testing

Run: `python3 -m pytest`

## Technologies

- Python
- FastAPI
- OpenAI SDK
- Responses API
- HTTP
- REST
- JSON
- JSON Schema
- OpenAPI / Swagger
- PyTest
