
def split_into_chunks(text, chunk_size=1200, overlap=200):
    chunks = []

    text = " ".join(text.split())

    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        # Try to end at a word boundary.
        if end < len(text):
            boundary = text.rfind(" ", start, end)

            if boundary > start:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        next_start = end - overlap

        # Ensure progress even for unusual input.
        start = max(next_start, start + 1)

    return chunks


def create_chunks(documents):
    all_chunks = []

    for document in documents:
        text_chunks = split_into_chunks(
            document["content"]
        )

        for index, chunk_text in enumerate(text_chunks):

            all_chunks.append({
                "chunk_id": (
                    f"{document['document_id']}_chunk_{index}"
                ),
                "document_id": document["document_id"],
                "title": document["title"],
                "category": document["category"],
                "source": document["source"],
                "text": chunk_text
            })

    return all_chunks
