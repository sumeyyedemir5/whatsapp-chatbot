import faiss
import numpy as np

from app.rag.embeddings.embedder import get_embedding


class FAISSStore:

    def __init__(self, dimension=1536):

        self.index = faiss.IndexFlatL2(dimension)
        self.texts = []

    def add(self, text: str):

        vector = np.array([get_embedding(text)], dtype="float32")

        self.index.add(vector)
        self.texts.append(text)

    def search(self, query: str, top_k: int = 3):

        query_vector = np.array(
            [get_embedding(query)],
            dtype="float32"
        )

        distances, indices = self.index.search(query_vector, top_k)

        results = []

        for i in indices[0]:
            if i < len(self.texts):
                results.append(self.texts[i])

        return results
