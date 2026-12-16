categorias = {
    "financeiro": ("boleto", "pagamento", "fatura", "cobrança", "financeiro", "pix", "transferência", "cartão de crédito", "cartão de débito"),
    "suporte_tecnico": ("erro", "problema", "bug", "falha", "crash", "lentidão", "instalação", "configuração", "atualização"),
    "cadastro_acesso": ("cadastro", "login", "senha", "acesso", "registro", "perfil", "conta", "recuperação de senha"),
    "comercial": ("produto", "serviço", "preço", "oferta", "campanha", "marketing")
}


print("Olá eu sou o SupportBot!")
while True:
     mensagem_original: str = input("Como eu posso ajudar?\n")
     print()
     mensagem_normalizada: str = mensagem_original.lower().strip()
     if mensagem_normalizada == "sair":
          print("Encerrando o SupportBot. Até logo!")
          break
     elif not any( caracter.isalpha() for caracter in mensagem_normalizada):
          print("Mensagem inválida. Por favor, digite uma mensagem válida.")
          continue

     for categoria, palavras in categorias.items():
          if any(palavra in mensagem_normalizada for palavra in palavras):
               print(f"Mensagem encaminhada para o setor {categoria}!")
               break
     else:
          print("Não foi possível determinar a categoria da mensagem. Mandando para Setor generalista... ")
