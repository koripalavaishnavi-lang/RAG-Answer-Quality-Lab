
from app.generator import generate_answer


def main():

    print("=" * 50)
    print("       RAG ANSWER QUALITY LAB")
    print("=" * 50)

    print("Ask questions about your documents.")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("Your question: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            result = generate_answer(question)

            print("\nANSWER:")
            print(result["answer"])

            print("\nSOURCES:")

            for source in result["sources"]:
                print(f"\n[{source['source_id']}] {source['title']}")
                print("Category:", source["category"])
                print("URL:", source["url"])
                print("Chunk:", source["chunk_id"])

        except Exception as error:
            print("\nError:", error)

        print("\n" + "=" * 50 + "\n")


if __name__ == "__main__":
    main()
