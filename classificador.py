class Classificador:
     def __init__(self, categorias: dict):
          self.categorias = categorias

     def classificar_mensagem(self, mensagem: str) -> list[str]:
          pontuacoes = {}
          for categoria, palavras in self.categorias.items():
               pontuacoes[categoria] = 0

               for palavra in palavras:
                    if palavra in mensagem:
                        pontuacoes[categoria] += 1

          categorias_candidatas = self.identificar_categorias_candidatas(pontuacoes)
          return categorias_candidatas



     def identificar_categorias_candidatas(self, valores: dict[str,int]) -> list[str]:
          maior_valor = max(valores.values(), default=1)
          lista_nova = []

          for categoria, pontuacao in valores.items():
               if pontuacao == maior_valor and pontuacao > 0:
                    lista_nova.append(categoria)

          return lista_nova
