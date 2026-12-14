
import json
import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app.retriever import retrieve_documents


def main():
    questions_path = PROJECT_ROOT / "evaluation" / "test_questions.json"
    output_path = PROJECT_ROOT / "results" / "retrieval_evaluation.json"

    with open(questions_path, "r", encoding="utf-8") as f:
        questions = json.load(f)

    results = []

    for q in questions:
        retrieved = retrieve_documents(q["question"], top_k=5)

        retrieved_ids = sorted(set(
            d["document_id"] for d in retrieved
        ))

        relevant_ids = q["relevant_document_ids"]

        hit = bool(set(relevant_ids) & set(retrieved_ids))

        results.append({
            "id": q["id"],
            "question": q["question"],
            "relevant_document_ids": relevant_ids,
            "retrieved_document_ids": retrieved_ids,
            "hit": hit
        })

    hits = sum(r["hit"] for r in results)

    summary = {
        "total_questions": len(results),
        "hits": hits,
        "misses": len(results) - hits,
        "retrieval_hit_rate": round(
            hits / len(results) * 100, 2
        ),
        "top_k": 5,
        "results": results
    }

    output_path.parent.mkdir(exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4, ensure_ascii=False)

    print("\n========== RETRIEVAL EVALUATION ==========")
    print("Total questions:", summary["total_questions"])
    print("Hits:", summary["hits"])
    print("Misses:", summary["misses"])
    print("Retrieval Hit Rate:", summary["retrieval_hit_rate"], "%")
    print("Saved to:", output_path)


if __name__ == "__main__":
    main()
