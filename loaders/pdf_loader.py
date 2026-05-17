from langchain_community.document_loaders import PyMuPDFLoader

def load_pdf(path):
    pdf_loader = PyMuPDFLoader(path)
    documents = pdf_loader.load()
    return documents

