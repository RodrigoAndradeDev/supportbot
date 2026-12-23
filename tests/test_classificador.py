from classificador import Classificador
from categorias import categorias
import pytest

classificador = Classificador(categorias)

@pytest.mark.parametrize("mensagem, categoria", [
    ("Preciso do boleto", ["financeiro"]),
    ("Estou com um erro", ["suporte_tecnico"]),
    ("Esqueci minha senha", ["cadastro_acesso"]),
    ("Qual o preço?", ["comercial"]),
    ("Bom dia", []),
    ("erro no pagamento", ["financeiro", "suporte_tecnico"]),
    ("erro e falha no pagamento", ["suporte_tecnico"]),
    ("esqueci minha senha de login", ["cadastro_acesso"]),
    ("boleto boleto boleto", ["financeiro"]),
    ("", [])
])

def test_classificar_mensagem(mensagem, categoria):
    result = classificador.classificar_mensagem(mensagem)
    assert result == categoria
 

