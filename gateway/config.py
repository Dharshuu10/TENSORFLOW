
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    LLM_API_KEY = os.getenv("LLM_API_KEY")
    LLM_BASE_URL = os.getenv("LLM_BASE_URL")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
    AUTOCOMPLETE_MODEL = "gpt-4o-mini"
    REFACTOR_MODEL = "gpt-4o"

settings = Settings()