from app.rag.vectorstore.faiss_store import FAISSStore


class Retriever:

    def __init__(self):

        self.store = FAISSStore()

    def retrieve(self, query: str):

        return self.store.search(query, top_k=3)
