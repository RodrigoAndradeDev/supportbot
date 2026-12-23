import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def get_gemini_api_key() -> str:
    
    if GEMINI_API_KEY:
        return GEMINI_API_KEY
    raise RuntimeError("Chave API não configurada")