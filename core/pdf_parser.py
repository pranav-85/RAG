import pdfplumber
from langchain.docstore.document import Document

def pdf_to_documents(path):
    documents = []
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                documents.append(Document(page_content=text, metadata={"page": i + 1}))
    return documents
