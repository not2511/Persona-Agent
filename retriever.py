import faiss
import numpy as np
from config import client, EMBEDDING_MODEL


class SimpleRetriever:
    def __init__(self, documents):
        self.documents = [doc.strip() for doc in documents if doc.strip()]
        self.index = None
        self.embeddings = []
        self._build_index()

    def _embed(self, text):
        response = client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=text
        )
        return np.array(response.data[0].embedding, dtype="float32")

    def _build_index(self):
        for doc in self.documents:
            self.embeddings.append(self._embed(doc))

        dimension = len(self.embeddings[0])
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(self.embeddings))

    def retrieve(self, query, k=3):
        query_embedding = self._embed(query)
        D, I = self.index.search(np.array([query_embedding]), k)
        return [self.documents[i] for i in I[0]]