from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from backend.ai_agent import get_response_from_ai_agent

load_dotenv()


class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    allow_search: bool


ALLOWED_MODEL_NAMES = [
    "llama-3.3-70b-versatile",
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
]

app = FastAPI(title="LangGraph Agent")


@app.post("/chat")
def chat_endpoint(request: RequestState):
    """API Endpoint to interact with the Chatbot using LangGraph"""
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": "Invalid model name. Kindly select a valid AI model"}

    # Pass the variables directly to agent
    response = get_response_from_ai_agent(
        llm_id=request.model_name,
        query=request.messages,
        allow_search=request.allow_search,
        system_prompt=request.system_prompt,
        provider=request.model_provider,
    )

    return {"response": response}


##Run on custom endpoint
# if __name__ == "__main__":
#     import uvicorn

#     uvicorn.run(app, host="127.0.0.1", port=9999)
