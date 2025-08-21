from langchain.embeddings import FAISS
import faiss
import numpy as np

class FAISSIndex:
    def __init__(self, dimension: int):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.embeddings = []

    def add_embeddings(self, embeddings: np.ndarray):
        self.index.add(embeddings)
        self.embeddings.extend(embeddings.tolist())

    def search(self, query_embedding: np.ndarray, k: int = 5):
        distances, indices = self.index.search(query_embedding, k)
        return distances, indices

    def save_index(self, path: str):
        faiss.write_index(self.index, path)

    def load_index(self, path: str):
        self.index = faiss.read_index(path)

    def get_embeddings(self):
        return np.array(self.embeddings)