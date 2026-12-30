
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


def create_router(embedding_model, vector_store, llm):

    router = APIRouter()

    class AskRequest(BaseModel):
        query: str
        top_k: int = 3

    @router.post("/ask")
    def ask_question(request: AskRequest):

        # Validate question
        if not request.query.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        if request.top_k < 1 or request.top_k > 10:
            raise HTTPException(
                status_code=400,
                detail="top_k must be between 1 and 10"
            )

        # Step 1: Generate query embedding
        query_embedding = (
            embedding_model.generate_query_embedding(
                request.query
            )
        )

        # Step 2: Retrieve relevant chunks
        results = vector_store.search(
            query_embedding,
            top_k=request.top_k
        )

        # Step 3: Filter low-relevance results
        SSIMILARITY_THRESHOLD = 0.45

        results = [
            result for result in results
            if result["score"] >= SIMILARITY_THRESHOLD
        ]

        if not results:
            return {
                "answer": (
                    "I couldn't find relevant information "
                    "in the knowledge base."
                ),
                "sources": [],
                "retrieved_chunks": 0,
                "answer_type": "not_found"
            }

        # Step 4: Build context
        context_parts = []

        for result in results:
            context_parts.append(
                f"Source: {result['file_name']}\n"
                f"Content: {result['chunk_text']}"
            )

        context = "\n\n".join(context_parts)

        # Step 5: Generate answer
        try:
            answer = llm.generate_answer(
                request.query,
                context
            )

        except RuntimeError as error:
            raise HTTPException(
                status_code=503,
                detail=f"LLM generation failed: {str(error)}"
            )

        # Step 6: Collect sources
        sources = []

        for result in results:
            source = {
                "file_name": result["file_name"],
                "chunk_id": result["chunk_id"],
                "score": round(result["score"], 4)
            }

            if "source_path" in result:
                source["source_path"] = result["source_path"]

            sources.append(source)

        return {
            "answer": answer,
            "sources": sources,
            "retrieved_chunks": len(results),
            "answer_type": "generated"
        }

    # NEW: Google Drive synchronization endpoint
    @router.post("/sync-drive")
    def sync_drive():

        try:
            from connectors.google_drive import sync_google_drive
            from ingest import ingest_documents

            # Step 1: Download documents from Google Drive
            downloaded_files = sync_google_drive()

            # Step 2: Process and index documents
            ingest_documents()

            # Step 3: Reload the updated FAISS database
            vector_store.load()

            return {
                "status": "success",
                "message": "Google Drive sync and ingestion completed.",
                "downloaded_files": downloaded_files,
                "total_vectors": vector_store.index.ntotal
            }

        except Exception as error:
            raise HTTPException(
                status_code=500,
                detail=f"Google Drive sync failed: {str(error)}"
            ) from error

    return router
