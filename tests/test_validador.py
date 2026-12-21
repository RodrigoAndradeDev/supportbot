from validador import mensagem_valida
import pytest

@pytest.mark.parametrize("mensagem, result", [
    ("Olá", True),
    ("", False),
    ("12345", False),
    ("Erro 404", True),
    ("!@#$%^&*()", False),
    ("   ", False),
    ("á", True),
    ("!@#$%^&*a1231413", True)
])

def test_mensagem_valida(mensagem, result):
    assert mensagem_valida(mensagem) == result


