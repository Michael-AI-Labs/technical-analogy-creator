from backend.services.prompt_builder import build_prompt
from backend.services.openai_service import generate_response


def generate_analogy(topic: str, mode: str) -> str:
    prompt = build_prompt(topic, mode)
    return generate_response(prompt)