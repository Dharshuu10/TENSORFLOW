import httpx
import time
from config import settings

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