
import json
import faiss
from pathlib import Path

from app.embeddings import generate_embeddings


CHUNKS_PATH = Path("data/chunks.json")
VECTOR_DIR = Path("data/vector_store")

INDEX_PATH = VECTOR_DIR / "index.faiss"
METADATA_PATH = VECTOR_DIR / "chunks.json"


def build_vector_store():

    print("Loading chunks...")

    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    texts = [chunk["text"] for chunk in chunks]

    print(f"Generating embeddings for {len(texts)} chunks...")

    embeddings = generate_embeddings(texts)

    dimension = embeddings.shape[1]

    # Inner product with normalized vectors = cosine similarity.
    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    VECTOR_DIR.mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(INDEX_PATH))

    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4, ensure_ascii=False)

    print("\nVector store created successfully!")
    print(f"Total vectors: {index.ntotal}")
    print(f"Vector dimensions: {dimension}")


def load_vector_store():

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError(
            "Vector store not found. Run build_vector_store() first."
        )

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    return index, chunks


def retrieve_documents(query, top_k=5):

    index, chunks = load_vector_store()

    query_embedding = generate_embeddings([query])

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        result = chunks[int(idx)].copy()

        result["similarity_score"] = float(score)

        results.append(result)

    return results
