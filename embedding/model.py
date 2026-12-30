
from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(self):
        # Load a lightweight pretrained embedding model
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def generate_embeddings(self, texts):
        """
        Convert a list of text chunks into vectors.
        """

        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings

    def generate_query_embedding(self, query):
        """
        Convert a user question into a vector.
        """

        embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding
