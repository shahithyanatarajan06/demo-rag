from tavily import TavilyClient
import os

def web_search(query):
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    results = client.search(query)
    return results["results"]