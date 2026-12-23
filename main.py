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
          mandar_mensagem_ao_usuario(categoria)



def mandar_mensagem_ao_usuario(categoria: list[str]):
     if (len(categoria) == 1):
          print(f"Mensagem encaminhada para o setor {categoria[0]}")
     elif(len(categoria)> 1): 
          escolha_para_usuario(categoria)
     else:
          print("Mensagem encaminhada para o setor generalista!")


def escolha_para_usuario(categoria: list[str]):
     lista_enumerada = enumerate(categoria)

     print(f"Qual destes setores você deseja que sua mensagem seja encaminhada?\n")
     
     while True:
          lista_enumerada = enumerate(categoria)
          for num, obj in lista_enumerada:
                    print(f"{num+1} -> {obj}\n")
          try:
               num_escolhido = int(input())
               if 1 <= num_escolhido <= (len(categoria)):
                    print(f"Mensagem encaminhada para o setor {categoria[num_escolhido-1]}")
                    break
               else:
                    print(f"O numero a escolher deve estar entre 1 e {len(categoria)}")
          except ValueError:
               print("Você deve escolher um dos numeros validos!")

if __name__ == "__main__":
     main()


