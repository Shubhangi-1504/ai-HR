
from embedding.model import EmbeddingModel
from search.vector_store import VectorStore

# Step 1: Create embedding model
model = EmbeddingModel()

# Step 2: Prepare sample documents
documents = [
    {
        "chunk_id": "doc_1",
        "file_name": "Refund_Policy.pdf",
        "chunk_text": "Customers can request refunds within 14 days."
    },
    {
        "chunk_id": "doc_2",
        "file_name": "Leave_Policy.docx",
        "chunk_text": "Employees receive annual leave."
    },
    {
        "chunk_id": "doc_3",
        "file_name": "IT_Security_SOP.txt",
        "chunk_text": "Lost laptops must be reported to IT."
    }
]

# Step 3: Generate embeddings
texts = [doc["chunk_text"] for doc in documents]

embeddings = model.generate_embeddings(texts)

# Step 4: Create vector store
store = VectorStore()

# Step 5: Add document vectors
store.add_documents(embeddings, documents)

# Step 6: Search
query = "How long do customers have to return products?"

query_embedding = model.generate_query_embedding(query)

results = store.search(query_embedding, top_k=2)

print("\nSEARCH RESULTS")

for result in results:
    print("\nFile:", result["file_name"])
    print("Score:", round(result["score"], 4))
    print("Content:", result["chunk_text"])

# Step 7: Save vector database
store.save()

print("\nVector database saved successfully!")
