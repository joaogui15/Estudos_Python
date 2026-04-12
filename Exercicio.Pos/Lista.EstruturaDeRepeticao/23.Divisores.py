#Faça um algoritmo que leia um numero positivo e imprima seus divisores.

#Recebendo o número positivo do usuário
numero = int(input('Digite um número positivo: ') )

#Verificando se o número é positivo
if numero > 0:
    print('Divisores de', numero, ':')
    for i in range(1, numero + 1):
        if numero % i == 0:
            print(i)
else:
    print('Por favor, digite um número positivo.')