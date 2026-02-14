from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

def load_retriever():

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-large"
    )

    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    return db.as_retriever(search_kwargs={"k": 5})