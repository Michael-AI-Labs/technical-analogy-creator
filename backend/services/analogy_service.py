from backend.services.prompt_builder import build_prompt


def generate_analogy(topic: str) -> str:

    prompt = build_prompt(topic)

    return f"""
## Analogy

Imagine {topic} is like a busy restaurant.

## Mapping

Workers are trying to update the same order at the same time.

## Takeaway

Coordination is needed to avoid conflicts.

---
Prompt Used:

{prompt}
"""