#faça um programa que leia um nome e imprima as 4 primeiras letras do nome.

#Lendo o nome do usuário
nome = input("Digite seu nome: ")

#Imprimindo as 4 primeiras letras do nome
if len(nome) > 4:
    print(f"As 4 primeiras letras do seu nome são: {nome[:4]}")
else:
    print("Seu nome está completo:", nome)