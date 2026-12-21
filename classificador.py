class Classificador:
     def __init__(self, categorias: dict):
          self.categorias = categorias

     def classificar_mensagem(self, mensagem: str) -> str:
          for categoria, palavras in self.categorias.items():
               if any(palavra in mensagem for palavra in palavras):
                    return categoria
          return "generalista"