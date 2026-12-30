
import faiss
import numpy as np
import json
from pathlib import Path


class VectorStore:

    def __init__(self, dimension=384):
        self.dimension = dimension

        # Inner product works as cosine similarity
        # because our embeddings are normalized.
        self.index = faiss.IndexFlatIP(dimension)

        # Store metadata corresponding to each vector
        self.metadata = []

    def add_documents(self, embeddings, documents):
        """
        Store document embeddings and their metadata.
        """

        if len(embeddings) == 0:
            return

        vectors = np.asarray(
            embeddings, dtype=np.float32
        )

        if vectors.ndim != 2 or vectors.shape[1] != self.dimension:
            raise ValueError("Invalid embedding dimensions")

        if len(vectors) != len(documents):
            raise ValueError("Embeddings and documents count mismatch")

        self.index.add(vectors)
        self.metadata.extend(documents)

    def search(self, query_embedding, top_k=3):
        """
        Find the most similar document chunks.
        """

        if self.index.ntotal == 0:
            return []

        query = np.asarray(
            query_embedding, dtype=np.float32
        ).reshape(1, -1)

        if query.shape[1] != self.dimension:
            raise ValueError("Invalid query embedding dimensions")

        k = min(top_k, self.index.ntotal)

        scores, indices = self.index.search(query, k)

        results = []

        for score, idx in zip(scores[0], indices[0]):

            if idx < 0:
                continue

            result = self.metadata[int(idx)].copy()
            result["score"] = float(score)

            results.append(result)

        return results

    def save(self, directory="data/vector_db"):
        """
        Persist FAISS index and metadata.
        """

        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)

        faiss.write_index(
            self.index,
            str(path / "index.faiss")
        )

        with open(path / "metadata.json", "w") as file:
            json.dump(self.metadata, file, indent=2)

    def load(self, directory="data/vector_db"):
        """
        Load saved FAISS index and metadata.
        """

        path = Path(directory)

        self.index = faiss.read_index(
            str(path / "index.faiss")
        )

        with open(path / "metadata.json", "r") as file:
            self.metadata = json.load(file)

        if self.index.ntotal != len(self.metadata):
            raise ValueError("Index and metadata are inconsistent")
