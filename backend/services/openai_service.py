import os
from functools import lru_cache

from openai import OpenAI


DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-5")


class OpenAIServiceError(RuntimeError):
    pass


@lru_cache(maxsize=1)
def get_client() -> OpenAI:
    return OpenAI()


def generate_response(prompt: str, model: str = DEFAULT_MODEL) -> str:
    try:
        response = get_client().responses.create(
            model=model,
            input=prompt,
            timeout=30,
        )
    except Exception as exc:
        raise OpenAIServiceError("OpenAI request failed") from exc

    return response.output_text
