# from models import CompletionRequest
# from gateway import app, CompletionRequest
from context_builder import extract_function_context
from llm_provider import call_llm
from cache import make_cache_key, get_cache, set_cache
from config import settings
# main.py, routing.py, etc.
from gateway.models import CompletionRequest, CompletionResponse
from gateway.context_builder import extract_function_context
from gateway.llm_provider import call_llm

async def handle_completion(req: CompletionRequest):

    cache_key = make_cache_key(req.dict())
    cached = get_cache(cache_key)
    if cached:
        return cached, 0

    cursor_line = req.code.count("\n", 0, req.cursor_position) + 1

    context = extract_function_context(req.code, cursor_line)

    messages = [
        {
            "role": "system",
            "content": "You are a senior Python engineer. Continue the code naturally. Do not repeat code."
        },
        {
            "role": "user",
            "content": context
        }
    ]

    suggestion, latency = await call_llm(settings.AUTOCOMPLETE_MODEL, messages)

    set_cache(cache_key, suggestion)

    return suggestion, latency