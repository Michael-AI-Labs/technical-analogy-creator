def build_prompt(
    topic: str,
    mode: str
):
    return f"""

Create a {mode} technical analogy for:

{topic}

Format:

1. Analogy
2. Mapping
3. Takeaway
"""