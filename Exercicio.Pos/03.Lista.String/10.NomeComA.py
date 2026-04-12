#Entre com um nome e imprima o nome somente se a primeira letra do nome for “a” (maiuscula ou minuscula).

#Lendo o nome do usuário
nome = input("Digite seu nome: ")

#Verificando se a primeira letra é 'a' ou 'A'
if nome[0].lower() == 'a' or nome[0].upper() == 'A':
    print(f"O nome digitado é: {nome}")
else:
    print("O nome não começa com a letra 'A'.")