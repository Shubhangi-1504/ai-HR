
def chunk_text(text, chunk_size=2000, overlap=300):
    """
    Divide document text into smaller overlapping chunks.
    """

    if not text or not text.strip():
        return []

    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    chunks = []
    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


def process_document(text, file_name, doc_id):
    """
    Chunk a document and attach metadata.
    """

    chunks = chunk_text(text)

    results = []

    for index, chunk in enumerate(chunks):

        results.append({
            "chunk_id": f"{doc_id}_{index}",
            "doc_id": doc_id,
            "file_name": file_name,
            "source": "gdrive",
            "chunk_index": index,
            "chunk_text": chunk
        })

    return results
