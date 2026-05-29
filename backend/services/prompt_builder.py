def build_prompt(topic: str) -> str:
    return f"""
Create a technical analogy for:

{topic}

Format:

1. Analogy
2. Mapping
3. Takeaway
"""