"""
LLM-based intent classification for complex queries.
"""

from openai import OpenAI

client = OpenAI()


SYSTEM_PROMPT = """
You are an intent classification system.

Return ONLY one label:

- greeting
- order
- rag
- handover

Rules:
- Be strict
- Choose the most relevant intent
"""


def llm_route_intent(message: str) -> str:

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()