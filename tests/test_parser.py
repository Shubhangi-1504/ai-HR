
from pathlib import Path
from processing.parser import extract_text

DATA_DIR = Path("data/drive_upload")

for file_path in DATA_DIR.rglob("*"):

    if file_path.is_file() and file_path.suffix.lower() in [
        ".pdf", ".docx", ".txt"
    ]:

        text = extract_text(str(file_path))

        print("\n" + "=" * 60)
        print("FILE:", file_path.name)
        print("EXTRACTED CHARACTERS:", len(text))
        print("PREVIEW:", text[:200])
