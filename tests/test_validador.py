from validador import mensagem_valida


def test_mensagem_valida():
    assert mensagem_valida("Olá") == True

def test_mensagem_vazia():
    assert mensagem_valida("") == False

def test_mensagem_numerica():
    assert mensagem_valida("12345") == False

def test_mensagem_com_letras_e_numeros():
    assert mensagem_valida("Erro 404") == True

def test_mensagem_com_caracteres_especiais():
    assert mensagem_valida("!@#$%^&*()") == False

def test_mensagem_com_espacos():
    assert mensagem_valida("   ") == False

def test_mensagem_com_acentos():
    assert mensagem_valida("á") == True

def test_mensagem_com_uma_letra_correta():
    assert mensagem_valida("!@#$%^&*a1231413") == True
