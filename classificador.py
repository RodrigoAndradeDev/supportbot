def classificar_mensagem(mensagem: str, categorias: dict) -> str:
     for categoria, palavras in categorias.items():
          if any(palavra in mensagem for palavra in palavras):
               return categoria
     return "generalista"