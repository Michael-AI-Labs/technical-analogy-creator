def build_prompt(topic: str, mode: str) -> str:
    return f"""
    
Create a {mode} technical analogy for:

{topic}

Format exactly:

1. Analogy
2. Mapping
3. Takeaway

Keep it concise:
- Analogy: 2 to 3 sentences max
- Mapping: 5 to 7 bullets max
- Takeaway: 1 to 2 sentences max
"""