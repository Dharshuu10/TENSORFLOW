import httpx
import time
from config import settings
# main.py, routing.py, etc.
from gateway.models import CompletionRequest, CompletionResponse
from gateway.context_builder import extract_function_context
from gateway.llm_provider import call_llm

async def call_llm(model: str, messages: list):
    start = time.time()

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            f"{settings.LLM_BASE_URL}/chat/completions",
            headers={
                "Authorization": f"Bearer {settings.LLM_API_KEY}"
            },
            json={
                "model": model,
                "messages": messages,
                "temperature": 0.2,
                "max_tokens": 300
            }
        )

    latency = int((time.time() - start) * 1000)

    result = response.json()
    return result["choices"][0]["message"]["content"], latency