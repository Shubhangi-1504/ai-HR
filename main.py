from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from embedding.model import EmbeddingModel
from search.vector_store import VectorStore
from api.routes import create_router
from llm.generator import LLMGenerator


app = FastAPI(
    title="Nimbus RAG API",
    description="Knowledge assistant powered by document retrieval",
    version="1.0.0"
)

# Enable communication with React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize embedding model
embedding_model = EmbeddingModel()


# Load FAISS vector database
vector_store = VectorStore()
vector_store.load()


# Initialize LLM
llm = LLMGenerator()


# Register API routes
app.include_router(
    create_router(
        embedding_model,
        vector_store,
        llm
    )
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Nimbus RAG API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "vector_count": vector_store.index.ntotal
    }
