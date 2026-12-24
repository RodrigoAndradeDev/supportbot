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

    try:
        response = requests.post(
            url,
            headers = headers ,
            json = body,
            timeout = 30
        )
        response.raise_for_status()
        resultado = response.json()

        return resultado["candidates"][0]["content"]["parts"][0]["text"]
    except requests.exceptions.HTTPError as erro:
        print("Erro HTTP: ", erro)
        print("Status: ", erro.response.status_code)
        raise
    except requests.exceptions.Timeout as erro:
        print("tempo limite da requisição excedido: ", erro)
        raise
    except requests.exceptions.ConnectionError as erro:
        print("falha na conexão com o Gemini: ", erro)
        raise
    except (KeyError, IndexError, requests.exceptions.JSONDecodeError) as erro:
        print("Resposta inválido recebida do Gemini:", erro)
        raise

print(gerar_resposta("Olá, tudo bem?"))