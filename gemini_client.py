from config import get_gemini_api_key
import requests

def gerar_resposta(mensagem: str) -> str:
    api_key = get_gemini_api_key()
    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json"
    }
    body={
        "contents": [
            {
                "parts": [
                    {
                        "text": mensagem
                    }
                ]
            }
        ]
    }
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
    
    response = requests.post(
        url,
        headers = headers ,
        json = body,
        timeout = 30
    )

    resultado = response.json()

    return resultado["candidates"][0]["content"]["parts"][0]["text"]








print(gerar_resposta("tudo bem?"))