
from processing.chunker import process_document

sample_text = """
Nimbus Retail has a refund policy.
Customers can request refunds within 14 days.
The product must be unused and in original packaging.
Refunds are processed within 5 business days.
""" * 100

chunks = process_document(
    sample_text,
    "Refund_Policy.pdf",
    "doc_001"
)

print("Total chunks:", len(chunks))

for chunk in chunks:
    print("\nChunk ID:", chunk["chunk_id"])
    print("File:", chunk["file_name"])
    print("Content:", chunk["chunk_text"][:100])
