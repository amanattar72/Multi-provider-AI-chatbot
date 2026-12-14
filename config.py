import os
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral:latest")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "You are a friendly assistant. Answer clearly and in a few sentences.")

SUPPORTED_PROVIDERS = ["ollama", "openai", "gemini"]

def get_configuration_error() -> str | None:
    if LLM_PROVIDER not in SUPPORTED_PROVIDERS:
        return (f"LLM_PROVIDER is {LLM_PROVIDER} which is not supported.")
    if LLM_PROVIDER == "openai" and not OPENAI_API_KEY:
        return "OPENAI_API_KEY is missing, add it to your .env file."
    if LLM_PROVIDER == "gemini" and not GEMINI_API_KEY:
        return "GEMINI_API_KEY is missing, add it to your .env file."
    return None