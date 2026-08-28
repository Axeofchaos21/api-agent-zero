import os

from openai import OpenAI, OpenAIError

from app.tools import TOOLS, execute_tool


MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-5.6"
)


MAX_TOOL_ROUNDS = 5


AGENT_INSTRUCTIONS = """
You are a Clash Royale player analytics assistant.

You have tools that can retrieve player profile
and deck information from a REST API.

Rules:

1. Use the tools whenever the answer depends on
   stored player data.

2. Do not invent trophy counts, arenas, decks,
   or other player-specific information.

3. If a tool reports that a player does not exist,
   explain that clearly.

4. You may call more than one tool when the user's
   question requires multiple kinds of information.

5. When asked to analyze a deck, retrieve the deck
   first, then provide a concise analysis.

6. Keep answers clear and reasonably concise.
"""


class AgentError(Exception):
    pass


def run_agent(
    question: str,
    player: str | None = None
):

    client = OpenAI()

    if player:

        user_input = (
            f"Player context: {player}\n"
            f"User question: {question}"
        )

    else:

        user_input = question


    conversation = [
        {
            "role": "user",
            "content": user_input
        }
    ]


    try:

        response = client.responses.create(
            model=MODEL,
            instructions=AGENT_INSTRUCTIONS,
            tools=TOOLS,
            input=conversation
        )


        for _ in range(MAX_TOOL_ROUNDS):

            function_calls = [
                item
                for item in response.output
                if item.type == "function_call"
            ]


            if not function_calls:

                return response.output_text


            # Preserve everything the model produced.
            conversation += response.output


            for call in function_calls:

                tool_result = execute_tool(
                    call.name,
                    call.arguments
                )


                conversation.append(
                    {
                        "type":
                            "function_call_output",

                        "call_id":
                            call.call_id,

                        "output":
                            tool_result
                    }
                )


            response = client.responses.create(
                model=MODEL,
                instructions=AGENT_INSTRUCTIONS,
                tools=TOOLS,
                input=conversation
            )


        raise AgentError(
            "Agent exceeded maximum tool rounds."
        )


    except OpenAIError as exc:

        raise AgentError(
            "OpenAI API request failed."
        ) from exc