from classificador import Classificador
from categorias import categorias
import pytest

classificador = Classificador(categorias)

@pytest.mark.parametrize("mensagem, categoria", [
    ("Preciso do boleto", "financeiro"),
    ("Estou com um erro", "suporte_tecnico"),
    ("Esqueci minha senha", "cadastro_acesso"),
    ("Qual o preço?", "comercial"),
    ("Bom dia", "generalista")
])

def test_categoria_financeiro(mensagem, categoria):
    result = classificador.classificar_mensagem(mensagem)
    assert result == categoria
 

