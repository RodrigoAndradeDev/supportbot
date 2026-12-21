from classificador import Classificador
import validador
from categorias import categorias

classificador = Classificador(categorias)

def main() -> None:
     print("Olá eu sou o SupportBot!")
     while True:
          print()
          mensagem_original: str = input("Como eu posso ajudar?\n")
          mensagem_normalizada: str = mensagem_original.lower().strip()
          if mensagem_normalizada == "sair":
               print("Encerrando o SupportBot. Até logo!")
               break
          elif not validador.mensagem_valida(mensagem_normalizada):
               print("Mensagem inválida. Por favor, digite uma mensagem válida.")
               continue

          categoria = classificador.classificar_mensagem(mensagem_normalizada)
          print(f"Mensagem encaminhada para o setor {categoria}!")


if __name__ == "__main__":
     main()