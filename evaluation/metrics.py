
def calculate_metrics(results):

    retrieval_results = [
        r for r in results
        if r.get("hit") is not None
    ]

    faithfulness_results = [
        r for r in results
        if r.get("faithful") is not None
    ]

    retrieval_hit_rate = (
        sum(r["hit"] for r in retrieval_results)
        / len(retrieval_results)
        if retrieval_results else 0.0
    )

    answer_faithfulness = (
        sum(r["faithful"] for r in faithfulness_results)
        / len(faithfulness_results)
        if faithfulness_results else 0.0
    )

    return {
        "retrieval_hit_rate": retrieval_hit_rate,
        "answer_faithfulness": answer_faithfulness,
        "retrieval_evaluated": len(retrieval_results),
        "faithfulness_evaluated": len(faithfulness_results)
    }
