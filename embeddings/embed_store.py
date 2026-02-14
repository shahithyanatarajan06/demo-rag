from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

def create_vector_store(documents):

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-large"
    )

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    vectorstore.persist()

    return vectorstore