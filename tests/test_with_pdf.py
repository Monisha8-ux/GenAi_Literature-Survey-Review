from utils.pdf_loader import load_pdfs
from utils.chunker import chunk_text
from utils.embeddings import create_vectorstore
from utils.retriever import generate_literature_review

# Load PDFs
documents = load_pdfs("data/papers")

# Chunk text
chunks = chunk_text(documents)

# Create vector store
vs = create_vectorstore(chunks)

# Ask a literature-style question
query = "Summarize the main methods and research gaps discussed in these papers."
answer = generate_literature_review(vs, query)

print("\n--- LITERATURE REVIEW OUTPUT ---\n")
print(answer)
