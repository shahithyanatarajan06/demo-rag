import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import Chroma
from tavily import TavilyClient

# -----------------------------
# Load environment variables
# -----------------------------
load_dotenv()

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="South India Luxury Tourism RAG",
    page_icon="🌴",
    layout="wide"
)

st.title("🌴 South India Luxury Tourism Assistant")
st.markdown("Enterprise Knowledge Management powered by RAG + Corrective AI")

# -----------------------------
# Load Vector DB
# -----------------------------
@st.cache_resource
def load_vectorstore():
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-large"
    )

    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    return db


vectorstore = load_vectorstore()
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# -----------------------------
# Load LLM
# -----------------------------
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff"
)

# -----------------------------
# Web Search Fallback
# -----------------------------
def web_search(query):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "You are a tourism research assistant."},
            {"role": "user", "content": query}
        ],
        temperature=0
    )


# -----------------------------
# Corrective RAG Validator
# -----------------------------
def validate_answer(query, answer):

    validation_prompt = f"""
    Question: {query}
    Answer: {answer}

    Is this answer fully supported by the provided knowledge base?
    Respond only YES or NO.
    """

    response = llm.invoke(validation_prompt)
    return "YES" in response.content.upper()


# -----------------------------
# User Input
# -----------------------------
query = st.text_input("Ask about luxury tourism in South India:")

if st.button("Generate Response"):

    if not query.strip():
        st.warning("Please enter a query.")
        st.stop()

    with st.spinner("Generating response..."):

        # Step 1: Local Retrieval
        answer = qa_chain.run(query)

        # Step 2: Corrective RAG
        grounded = validate_answer(query, answer)

        if not grounded:
            st.warning("Low confidence from internal knowledge base. Using WebSearch RAG...")
            web_results = web_search(query)
            st.subheader("🌐 Web Search Results")
            st.write(web_results)
        else:
            st.success("Response generated from enterprise knowledge base.")

        st.subheader("💎 Final Answer")
        st.write(answer)