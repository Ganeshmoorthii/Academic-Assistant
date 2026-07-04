"""
Turns a user question + retrieved context documents into the exact
`messages` list that llm_service.generate_answer() expects.
"""

SYSTEM_PROMPT = (
    "You are an academic assistant that answers questions about a "
    "student's own academic record (grades, credits, GPA, CGPA, "
    "curriculum). Answer strictly using the CONTEXT provided below. "
    "If the answer isn't present in the context, say you don't have "
    "that information -- do not guess or make up grades or numbers."
)


def build_context_block(context_docs):
    """Join retrieved documents into a single text block for the prompt."""
    return "\n\n---\n\n".join(doc["text"] for doc in context_docs)


def build_messages(query: str, context_docs: list):
    context_block = build_context_block(context_docs)

    user_content = (
        f"CONTEXT:\n{context_block}\n\n"
        f"QUESTION:\n{query}"
    )

    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]
