import os
from pathlib import Path

import requests
from dotenv import load_dotenv


# Keep the .env file in the parent directory of the dashboard folder.
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Use the exact model already defined in the original project.
OPENROUTER_MODEL = "nvidia/nemotron-3.5-super-vl:free"


def ask_openrouter(
    messages: list[dict],
    temperature: float = 0.3,
    max_tokens: int = 1200,
    timeout: int = 60
) -> str:
    """
    Send a text-only conversation to the configured OpenRouter model.

    The model identifier is intentionally fixed to the one used by the
    original project. No image or other multimodal content is submitted.
    """

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError(
            f"OPENROUTER_API_KEY was not found. Expected .env at: {ENV_PATH}"
        )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": OPENROUTER_MODEL,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "reasoning": {
            "enabled": True
        }
    }

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        json=payload,
        timeout=timeout
    )

    response.raise_for_status()

    result = response.json()

    try:
        content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError(
            f"Unexpected response structure from OpenRouter: {result}"
        ) from error

    if not isinstance(content, str) or not content.strip():
        raise ValueError("OpenRouter returned an empty assistant response.")

    return content.strip()