
# Nimbus RAG

An enterprise knowledge assistant powered by Retrieval-Augmented Generation (RAG).

Nimbus RAG allows users to ask questions about internal company documents and receive context-aware answers with relevant document sources.

## Features

- Document ingestion from PDF, DOCX and TXT files.
- Text extraction and document chunking.
- Semantic search using vector embeddings.
- FAISS-based vector storage.
- LLM-powered answer generation using Ollama.
- Source attribution for generated answers.
- Similarity threshold filtering.
- FastAPI REST API.
- Google Drive integration support.
- Protection against unsupported or irrelevant answers.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| API | FastAPI |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| LLM | Ollama |
| Document Processing | PyPDF, python-docx |
| Numerical Computing | NumPy |
| API Server | Uvicorn |

## Project Structure

```text
nimbus-rag/
│
├── api/
│   └── routes.py
│
├── connectors/
│
├── data/
│   ├── drive_upload/
│   └── vector_db/
│
├── embedding/
│   └── model.py
│
├── llm/
│   └── generator.py
│
├── processing/
│   ├── parser.py
│   └── chunker.py
│
├── search/
│   └── vector_store.py
│
├── tests/
│
├── ingest.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd nimbus-rag
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate it:

Mac/Linux:
```bash
source venv/bin/activate
```

Windows:
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Ollama

Install Ollama and download the configured model.

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running locally.

## Document Ingestion

Place your documents inside:

```text
data/drive_upload/
```

Supported formats:
- PDF
- DOCX
- TXT

Run:

```bash
python ingest.py
```

This process extracts text, creates chunks, generates embeddings and stores vectors.

## Run the API

```bash
uvicorn main:app --reload
```

API URL:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## API Usage

### POST /ask

Ask a question using the indexed documents.

Example request:

```json
{
  "query": "How many days do customers have to request a refund?",
  "top_k": 3
}
```

Example response:

```json
{
  "answer": "Customers have 14 days from delivery to request a refund.",
  "sources": [
    {
      "file_name": "Refund_Policy.pdf",
      "chunk_id": "Refund_Policy_0",
      "score": 0.5718
    }
  ],
  "retrieved_chunks": 1,
  "answer_type": "generated"
}
```

## How It Works

1. Documents are loaded and parsed.
2. Extracted text is divided into smaller chunks.
3. Each chunk is converted into a vector embedding.
4. Embeddings are stored in the FAISS vector database.
5. User questions are converted into embeddings.
6. Relevant document chunks are retrieved through semantic search.
7. Retrieved context is passed to the LLM.
8. The LLM generates an answer grounded in the retrieved documents.
9. The API returns the answer and source information.

## Future Improvements

- Role-based document access.
- Improved document version management.
- Advanced retrieval and reranking.
- Conversation history.
- Web-based chat interface.
- Production deployment.

---

**Nimbus RAG — Making enterprise knowledge accessible through AI.**
