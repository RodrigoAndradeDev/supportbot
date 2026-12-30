import json
import requests
from collections.abc import Callable
from classificador import Classificador
from categorias import categorias
from gemini_client import classificar_mensagem_ia
import time

classificador_tradicional = Classificador(categorias)


def carregar_dataset() -> list[dict]:
    with open("avaliacao/dataset.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def filtrar_dataset(dados: list[dict], conjunto: str) -> list[dict]:
    return [
        registro for registro in dados
        if registro["conjunto"] == conjunto
    ]



def avaliar_classificador(
    dados: list[dict],
    classificador: Callable[[str], list[str]],
    nome: str
) -> None:

    acertos = 0
    falhas = 0
    total = len(dados)
    latencias = []

    for registro in dados:
        mensagem = registro["mensagem"].lower().strip()
        categoria_esperada = registro["categorias_esperadas"]

        inicio = time.perf_counter()

        try:
            categoria_obtida = classificador(mensagem)

        except (
            requests.exceptions.RequestException,
            ValueError,
            KeyError,
            IndexError,
            RuntimeError
        ) as erro:
            falhas += 1

            print(f"Mensagem: {mensagem}")
            print(f"Esperado: {categoria_esperada}")
            print(f"Falha: {erro}\n")

            continue

        finally:
            fim = time.perf_counter()
            duracao = fim - inicio
            latencias.append(duracao)

        if set(categoria_esperada) == set(categoria_obtida):
            acertos += 1

        print(f"Mensagem: {mensagem}")
        print(f"Esperado: {categoria_esperada}")
        print(f"Obtido: {categoria_obtida}\n")

    acuracia = (acertos / total) * 100 if total > 0 else 0

    latencia_media = (
        sum(latencias) / len(latencias)
        if latencias else 0
    )

    print(f"=== {nome} ===")
    print(f"Total de mensagens: {total}")
    print(f"Acertos: {acertos}")
    print(f"Erros de classificação: {total - acertos - falhas}")
    print(f"Falhas de processamento: {falhas}")
    print(f"Acurácia: {acuracia:.2f}%")
    print(f"Latência média: {latencia_media:.4f} segundos\n")


if __name__ == "__main__":
    dados = carregar_dataset()
    dados_desenvolvimento = filtrar_dataset(dados, "desenvolvimento")

    avaliar_classificador(
        dados_desenvolvimento,
        classificador_tradicional.classificar_mensagem,
        "Classificador tradicional"
    )

    avaliar_classificador(
        dados_desenvolvimento,
        classificar_mensagem_ia,
        "Classificador Gemini"
    )