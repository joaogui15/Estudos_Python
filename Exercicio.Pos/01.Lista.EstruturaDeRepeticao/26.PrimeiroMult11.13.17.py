#Faça um algoritmo que encontre o primeiro multiplo de 11, 13 ou 17 após um número dado.

#Recebendo o número do usuário
numero = int(input('Digite um número inteiro: ') )

while True:
    numero += 1
    if numero % 11 == 0 or numero % 13 == 0 or numero % 17 == 0:
        print('O primeiro múltiplo de 11, 13 ou 17 após o número dado é:', numero)
        break