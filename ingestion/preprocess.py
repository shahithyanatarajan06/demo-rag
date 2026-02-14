# ingestion/preprocess.py

from langchain.text_splitter import RecursiveCharacterTextSplitter

def split_documents(documents):
    """
    Splits documents using RecursiveCharacterTextSplitter.
    Compatible with langchain==0.1.16
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    split_docs = text_splitter.split_documents(documents)

    return split_docs