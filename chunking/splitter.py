from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

def document_splitter(docs):
    doc_splitter = RecursiveCharacterTextSplitter(
        separators =["\n\n", "\n", " ", ''],
        chunk_size=500,
        chunk_overlap=100,
        length_function=len
    )

    chunks = doc_splitter.split_documents(docs)
    return chunks