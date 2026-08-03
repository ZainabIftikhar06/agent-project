import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# 1. Load environment variables from .env file
load_dotenv()

class Settings:
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    MODEL_NAME: str = "llama-3.3-70b-versatile"

settings = Settings()

def get_llm(temperature: float = 0.0) -> ChatGroq:
    """Utility function to initialize the LLM client securely."""
    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not configured in the environment variables.")
        
    return ChatGroq(
        model=settings.MODEL_NAME,
        temperature=temperature,
        groq_api_key=settings.GROQ_API_KEY
    )