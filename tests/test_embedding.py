
from embedding.model import EmbeddingModel

model = EmbeddingModel()

texts = [
    "Customers can request refunds within 14 days.",
    "Employees receive annual leave.",
    "Lost laptops must be reported to IT."
]

embeddings = model.generate_embeddings(texts)

print("Embedding shape:", embeddings.shape)

query = "What is the customer refund period?"

query_embedding = model.generate_query_embedding(query)

print("Query shape:", query_embedding.shape)

print("Embedding dimension:", embeddings.shape[1])

print("Embedding test successful!")
