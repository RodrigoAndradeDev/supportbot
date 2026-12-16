def mensagem_valida(mensagem: str) -> bool:
     return any(caracter.isalpha() for caracter in mensagem)