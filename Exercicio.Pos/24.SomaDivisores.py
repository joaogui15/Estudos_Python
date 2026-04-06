#Escreva um programa que leia um numero inteiro e calcule a soma de todos os divisores desse numero, 
#com exceção dele próprio. Ex: a soma dos divisores do numero 66 é 1 + 2 + 3 + 6 + 11 + 22 + 33 = 78

#Recebendo o número inteiro do usuário
numero = int(input('Digite um número inteiro: ') )

while numero <= 0:
    print('Por favor, digite um número inteiro positivo:')
    numero = int(input() )

soma_divisores = 0
print('Divisores de', numero, 'exceto ele próprio:')
for i in range(1, numero):
    if numero % i == 0:
        soma_divisores += i

print('A soma dos divisores é:', soma_divisores)