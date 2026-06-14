def build_prompt(context, query):
    return f"""Use ONLY the context.

Context:
{context}

Question:
{query}
"""