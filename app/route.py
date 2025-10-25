from fastapi import APIRouter, FastAPI
from app.model import RequestState
from agents.ai_agents import get_response_from_agent

router = APIRouter()

allowed_models_name = ["gpt-3.5-turbo", "gpt-4", "gpt-4o-mini"]

@router.post("/chat")
def chat_endpoint(request: RequestState):
	if request.model_name not in allowed_models_name:
		return "Model not allowed."
	response = get_response_from_agent(
		llm_id=request.model_name,
		query=request.messages,
		allow_search=request.allow_search,
		system_prompt=request.system_prompt,
		provider=request.model_provider
	)

	return response

app = FastAPI()
app.include_router(router)

if __name__ == "__main__":
	import uvicorn
	uvicorn.run(app, host="0.0.0.0", port=8000)