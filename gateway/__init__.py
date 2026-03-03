 # gateway/__init__.py
# from .main import app
# from .models import CompletionRequest, CompletionResponse
# from .routing import handle_completion
from gateway.models import CompletionRequest, CompletionResponse
from gateway.context_builder import extract_function_context
from gateway.llm_provider import call_llm