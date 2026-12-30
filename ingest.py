
from pathlib import Path


    # Continue with document processing

from processing.parser import extract_text
from processing.chunker import process_document
from embedding.model import EmbeddingModel
from search.vector_store import VectorStore


DATA_DIR = Path("data/drive_upload")

def ingest_documents():

    embedding_model = EmbeddingModel()
    vector_store = VectorStore()

    all_chunks = []

    supported_extensions = [".pdf", ".docx", ".txt"]

    for file_path in DATA_DIR.rglob("*"):

        if not file_path.is_file():
            continue

        # Skip archived documents
        if "Archive" in file_path.parts:
            print(f"Skipping archived file: {file_path.name}")
            continue

        if file_path.suffix.lower() not in supported_extensions:
            continue


        # Never index restricted documents without authorization.
        if "Restricted" in file_path.parts:
            print("Skipping restricted file:", file_path.name)
            continue

        print("\nProcessing:", file_path.name)

        text = extract_text(str(file_path))

        if not text.strip():
            print("Skipping empty document:", file_path.name)
            continue

        doc_id = file_path.stem

        chunks = process_document(
            text,
            file_path.name,
            doc_id
        )

        # Preserve source information for retrieval.
        for chunk in chunks:
            chunk["source_path"] = str(file_path.relative_to(DATA_DIR))

        all_chunks.extend(chunks)

        print("Chunks created:", len(chunks))

    if not all_chunks:
        print("No documents were successfully processed.")
        return

    print("\nGenerating embeddings...")

    texts = [chunk["chunk_text"] for chunk in all_chunks]

    embeddings = embedding_model.generate_embeddings(texts)

    print("Storing vectors...")

    vector_store.add_documents(embeddings, all_chunks)

    vector_store.save()

    print("\nINGESTION COMPLETED")
    print("Total chunks:", len(all_chunks))
    print("Total vectors:", vector_store.index.ntotal)


if __name__ == "__main__":
    ingest_documents()
