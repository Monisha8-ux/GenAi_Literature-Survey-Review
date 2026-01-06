from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(documents, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = []

    for doc in documents:
        text = doc["text"]
        source = doc["source"]

        split_texts = splitter.split_text(text)

        for chunk in split_texts:
            chunks.append({
                "text": chunk,
                "source": source
            })

    return chunks
