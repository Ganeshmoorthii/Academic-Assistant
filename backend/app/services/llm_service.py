"""
Thin wrapper around OpenRouter's OpenAI-compatible chat completions API.

OpenRouter speaks the same protocol as OpenAI, so we reuse the official
`openai` Python client and just point it at OpenRouter's base_url with
an OpenRouter API key.
"""

from openai import OpenAI

from app.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, OPENROUTER_MODEL

_client = None


def get_client():
    """Lazily create the OpenAI client (singleton) pointed at OpenRouter."""
    global _client
    if _client is None:
        _client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url=OPENROUTER_BASE_URL,
        )
    return _client


def generate_answer(messages, temperature=0.3):
    """
    Send a list of chat messages to OpenRouter and return the reply text.

    messages: list of {"role": "system"|"user"|"assistant", "content": str}
    """
    client = get_client()

    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=messages,
        temperature=temperature,
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    # Quick manual smoke test:
    #   python -m app.services.llm_service
    reply = generate_answer([
        {"role": "user", "content": "Say hello in exactly 5 words."}
    ])
    print(reply)
