import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.embeddings import create_vectorstore
from utils.retriever import generate_literature_review

# Dummy text (acts like paper content)
chunks = [
    "This paper studies deep learning models in healthcare.",
    "Convolutional neural networks are widely used for medical imaging.",
    "A key research gap is the lack of real-world clinical datasets."
]

# Create vector store
vs = create_vectorstore(chunks)

# Ask a question
query = "What research gaps are mentioned?"
answer = generate_literature_review(vs, query)

print("\n--- GENERATED ANSWER ---\n")
print(answer)
