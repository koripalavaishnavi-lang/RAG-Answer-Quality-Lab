
import json
from pathlib import Path

from app.document_loader import load_documents
from app.chunking import create_chunks


def main():

    print("Loading documents...")

    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")

    print("\nCreating text chunks...")

    chunks = create_chunks(documents)

    print(f"Total chunks created: {len(chunks)}")

    output_path = Path("data/chunks.json")

    output_path.write_text(
        json.dumps(chunks, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"\nChunks saved to: {output_path}")

    print("\n========== DATASET SUMMARY ==========")

    print(f"Documents: {len(documents)}")
    print(f"Chunks: {len(chunks)}")

    if chunks:
        print("\nFirst chunk preview:")
        print(chunks[0]["text"][:300])


if __name__ == "__main__":
    main()
