from langchain_groq import ChatGroq

def generate_literature_review(vectorstore, query):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # ✅ NEW LangChain API
    docs = retriever.invoke(query)

    context = "\n\n".join(
        f"Source: {doc.metadata['source']}\n{doc.page_content}"
        for doc in docs
    )

    prompt = f"""
You are an academic research assistant.

Based on the following extracted research paper content, write a structured
literature review highlighting:
1. Main methods used
2. Key findings
3. Research gaps and limitations

Content:
{context}

Literature Review:
"""

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2
    )

    response = llm.invoke(prompt)
    return response.content
