import json

import requests

from categorias import categorias
from config import get_gemini_api_key
from prompts import PROMPT_CLASSIFICACAO

def gerar_resposta(mensagem: str) -> str:
    api_key = get_gemini_api_key()
    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json"
    }
    body={
        "systemInstruction": {
        "parts": [
            {
                "text": PROMPT_CLASSIFICACAO
            }
        ]
    },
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

def classificar_mensagem_ia(mensagem: str) -> list[str]:
    mensagem_ia = gerar_resposta(mensagem)
    mensagem_ia = json.loads(mensagem_ia)

    if not isinstance(mensagem_ia, list):
        raise ValueError("A resposta deve ser uma lista")

    if not mensagem_ia:
        raise ValueError("A lista de categorias está vazia")

    for categoria in mensagem_ia:
        if not isinstance(categoria, str):
            raise ValueError("A categoria deve ser uma string")

        if categoria not in categorias and categoria != "generalista":
            raise ValueError(f"Categoria inválida: {categoria}")

    if len(mensagem_ia) != len(set(mensagem_ia)):
        raise ValueError("Existem categorias duplicadas")

    if "generalista" in mensagem_ia:
        if len(mensagem_ia) > 1:
            raise ValueError("Generalista não pode acompanhar outras categorias")

        return []

    return mensagem_ia
