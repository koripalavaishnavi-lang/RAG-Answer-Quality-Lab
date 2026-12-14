
from pathlib import Path


DOCUMENT_DIR = Path("data/documents")


def load_documents():
    documents = []

    files = list(DOCUMENT_DIR.rglob("*.txt"))

    for file_path in files:
        try:
            text = file_path.read_text(encoding="utf-8")

            lines = text.splitlines()

            title = file_path.stem.replace("_", " ").title()
            source = ""

            for line in lines[:5]:
                if line.startswith("TITLE:"):
                    title = line.replace("TITLE:", "", 1).strip()

                elif line.startswith("SOURCE:"):
                    source = line.replace("SOURCE:", "", 1).strip()

            # Remove the TITLE and SOURCE header.
            content = text.split("\n\n", 1)[-1].strip()

            if not content:
                print(f"Skipping empty document: {file_path}")
                continue

            category = file_path.parent.name

            documents.append({
                "document_id": file_path.stem,
                "title": title,
                "category": category,
                "source": source,
                "content": content
            })

        except Exception as error:
            print(f"Error loading {file_path}: {error}")

    return documents
