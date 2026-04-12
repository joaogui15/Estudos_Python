#Escreva um algoritmo que leia certa quantidade de numeros e imprima o maior deles e quantas vezes o maior numero foi lido. 
#A quantidade de numeros a serem lidos deve ser fornecida pelo usuario.

quantidade = int(input("Digite a quantidade de números a serem lidos: "))

maior_numero = None
contador_maior = 0

for i in range(quantidade):
    numero = int(input("Digite um número: "))

    if maior_numero is None or numero > maior_numero:
        maior_numero = numero
        contador_maior = 1
    elif numero == maior_numero:
        contador_maior += 1

print("O maior número é:", maior_numero)
print("O maior número foi lido", contador_maior, "vezes.")