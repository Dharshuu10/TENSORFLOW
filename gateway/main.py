from fastapi import FastAPI
# from models import CompletionRequest
# from gateway import app, CompletionRequest,CompletionResponse
from routing import handle_completion
# main.py, routing.py, etc.
from gateway.models import CompletionRequest, CompletionResponse
from gateway.context_builder import extract_function_context
from gateway.llm_provider import call_llm

app = FastAPI()

@app.post("/complete", response_model=CompletionResponse)
async def complete(req: CompletionRequest):
    suggestion, latency = await handle_completion(req)
    return CompletionResponse(
        suggestion=suggestion,
        latency_ms=latency
    )