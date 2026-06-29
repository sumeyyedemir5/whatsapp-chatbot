from openai import OpenAI
from app.rag.retriever import Retriever

client = OpenAI()


class RAGService:

    def __init__(self):

        self.retriever = Retriever()


    def answer(self, question: str):

        context_docs = self.retriever.retrieve(question)

        context = "\n".join(context_docs)

        prompt = f"""
You are a company assistant.

Use ONLY the context below:

CONTEXT:
{context}

QUESTION:
{question}

Answer clearly and concisely.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a strict RAG system."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content
