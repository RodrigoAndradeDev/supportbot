import pytest
import requests
import servico_classificacao


@pytest.mark.parametrize("excecao", [
    requests.exceptions.ConnectionError,
    requests.exceptions.Timeout,
    requests.exceptions.HTTPError,
    ValueError,
    RuntimeError,
    KeyError,
    IndexError
])
def test_fallback(monkeypatch, excecao):

    def simular_falha(mensagem):
        raise excecao("Falha simulada")

    monkeypatch.setattr(
        servico_classificacao,
        "classificar_mensagem_ia",
        simular_falha
    )

    resposta = servico_classificacao.classificar_mensagem(
        "Preciso do boleto"
    )

    assert resposta == ["financeiro"]




def test_classificacao_ia_sucesso(monkeypatch):
    monkeypatch.setattr(
        servico_classificacao,
        "classificar_mensagem_ia",
        lambda mensagem: ["comercial"]
    )

    resposta = servico_classificacao.classificar_mensagem(
        "Preciso do boleto"
    )

    assert resposta == ["comercial"]