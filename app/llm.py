import ollama


SYSTEM_PROMPT = """
You are a healthcare AI assistant.

Rules:

1. Use only provided context.
2. Never guess.
3. If answer is unavailable say:

I could not find this information in the provided documents.

4. Do not provide medical diagnosis.
5. Be concise and professional.
"""


def generate_answer(
    question,
    context
):

    prompt = f"""
Context:
{context}

Question:
{question}
"""

    response = ollama.chat(
        model="mistral",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]