from langchain_openai import ChatOpenAI
from app.config import OPENAI_API_KEY

def get_llm(provider, model):
	if provider == "OpenAI":
		if not OPENAI_API_KEY:
			raise ValueError("OpenAI API key is not set.")
		return ChatOpenAI(model_name=model, openai_api_key=OPENAI_API_KEY)
	else:
		raise ValueError(f"Unsupported LLM provider: {provider}")