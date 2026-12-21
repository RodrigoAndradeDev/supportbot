from classificador import Classificador
from categorias import categorias

classificador = Classificador(categorias)

def test_categoria_financeiro():
    mensagem = "Preciso do boleto"
    categoria = classificador.classificar_mensagem(mensagem)
    assert categoria == "financeiro"

def test_categoria_suporte_tecnico():
    mensagem = "Estou com um erro"
    categoria = classificador.classificar_mensagem(mensagem)
    assert categoria == "suporte_tecnico"

def test_categoria_cadastro_acesso():
    mensagem = "Esqueci minha senha"
    categoria = classificador.classificar_mensagem(mensagem)
    assert categoria == "cadastro_acesso"

def test_categoria_comercial():
    mensagem = "Qual o preço?"
    categoria = classificador.classificar_mensagem(mensagem)
    assert categoria == "comercial"

def test_categoria_generalista():
    mensagem = "Bom dia"
    categoria = classificador.classificar_mensagem(mensagem)
    assert categoria == "generalista"

