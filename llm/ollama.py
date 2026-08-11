import requests

from backend.config import (
    OLLAMA_BASE_URL,
    OLLAMA_MODEL
)


def ask_ollama(prompt):
    """Send a prompt to Ollama and return the response."""

    url = f"{OLLAMA_BASE_URL}/api/generate"

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        url,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return data.get("response", "")


def generate_response(prompt):
    """Alias for general LLM responses."""

    return ask_ollama(prompt)