
from app.retriever import retrieve_documents


query = "What are Python lists and how are they used?"

results = retrieve_documents(query, top_k=5)

print("\nUSER QUERY:")
print(query)

print("\nTOP 5 RETRIEVED RESULTS:")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Title:", result["title"])
    print("Category:", result["category"])
    print("Similarity:", round(result["similarity_score"], 4))
    print("Chunk ID:", result["chunk_id"])
    print("Content:", result["text"][:300])
    print("-" * 60)
