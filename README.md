# 🌴 South India Luxury Tourism RAG

Enterprise-grade Retrieval-Augmented Generation (RAG) system built using LangChain, OpenAI, ChromaDB, and Streamlit.

This project demonstrates Corrective RAG with web fallback for reliable knowledge retrieval in the luxury tourism domain.

---

## 🚀 Features

- ✅ Enterprise Knowledge Base using ChromaDB
- ✅ OpenAI Embeddings (text-embedding-3-large)
- ✅ GPT-4o-mini LLM Integration
- ✅ RetrievalQA Chain (LangChain)
- ✅ Corrective RAG Validation Layer
- ✅ Tavily Web Search Fallback
- ✅ Streamlit UI
- ✅ Persistent Vector Store

---

## 🏗️ Architecture

User Query  
↓  
Vector Retrieval (ChromaDB)  
↓  
LLM Generation (GPT-4o-mini)  
↓  
Corrective Validation  
↓  
If Low Confidence → Web Search Fallback  

---

## 🛠️ Tech Stack

- Python 3.11
- LangChain (0.1.x)
- OpenAI API
- ChromaDB
- Tavily API
- Streamlit
- python-dotenv

---

## 📦 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/south-india-tourism-rag.git
cd south-india-tourism-rag
