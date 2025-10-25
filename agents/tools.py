from langchain_community.tools.tavily_search import TavilySearchResults
from app.config import TAVILY_API_KEY

def get_tools(enable: bool):
	if not enable:
		return []
	
	if not TAVILY_API_KEY:
		print("Warning: TAVILY_API_KEY not set. Search functionality disabled.")
		return []
	
	return [TavilySearchResults(max_results=2, api_key=TAVILY_API_KEY)]