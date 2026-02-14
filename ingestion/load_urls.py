from langchain_community.document_loaders import WebBaseLoader

def load_urls(url_list):
    documents = []
    for url in url_list:
        loader = WebBaseLoader(url)
        documents.extend(loader.load())
    return documents