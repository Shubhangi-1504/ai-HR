
from pathlib import Path
from pypdf import PdfReader
from docx import Document


def extract_text(file_path: str) -> str:
    """
    Extract text from PDF, DOCX and TXT files.
    """

    path = Path(file_path)
    extension = path.suffix.lower()

    try:
        # Extract text from PDF
        if extension == ".pdf":
            reader = PdfReader(str(path))

            text = ""
            for page in reader.pages:
                page_text = page.extract_text() or ""
                text += page_text + "\n"

        # Extract text from Word documents
        elif extension == ".docx":
            document = Document(str(path))

            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        # Extract text from TXT files
        elif extension == ".txt":
            text = path.read_text(
                encoding="utf-8",
                errors="replace"
            )

        else:
            print(f"Unsupported file: {path.name}")
            return ""

        # Clean and normalize text
        text = " ".join(text.split())

        return text

    except Exception as error:
        print(f"Error processing {path.name}: {error}")
        return ""
