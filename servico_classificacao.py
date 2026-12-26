from classificador import Classificador
from categorias import categorias
from gemini_client import classificar_mensagem_ia
import requests

classificador_tradicional = Classificador(categorias)

def classificar_mensagem(mensagem: str) -> list[str]:
    try:
        return classificar_mensagem_ia(mensagem)
    except (requests.exceptions.RequestException, ValueError, KeyError, RuntimeError, IndexError) as erro:
        print("fallback add")
        return classificador_tradicional.classificar_mensagem(mensagem)

    