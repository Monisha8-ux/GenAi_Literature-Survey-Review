import os
from PyPDF2 import PdfReader

def load_pdfs(folder_path):
    documents = []

    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".pdf"):
            file_path = os.path.join(folder_path, filename)

            reader = PdfReader(file_path)
            text = ""

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

            if text.strip():
                documents.append({
                    "text": text,
                    "source": filename
                })

    return documents
