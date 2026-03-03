from pydantic import BaseModel
from typing import Optional

class CompletionRequest(BaseModel):
    file_path: str
    cursor_position: int
    code: str
    user_id: str

class CompletionResponse(BaseModel):
    suggestion: str
    latency_ms: int