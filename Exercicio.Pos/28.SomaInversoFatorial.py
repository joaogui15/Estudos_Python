#Faça um programa que leia um valor N inteiro e positivo, calcule e mostre o valor E,
#conforme a formula a seguir: E = 1 + 1/1! + 1/2! + 1/3! + ... + 1/N!

#Recebendo o valor de N do usuário
N = int(input('Digite um valor inteiro e positivo para N: ') )

while N <= 0:
    print('Por favor, digite um valor inteiro e positivo para N:')
    N = int(input() )

#Calculando o valor de E
E = 1  # Começamos com o termo 1
fatorial = 1  # Variável para calcular o fatorial

for i in range(1, N + 1):
    fatorial *= i  # Calcula o fatorial de i
    E += 1 / fatorial  # Adiciona o termo 1/i! à soma

print('O valor de E é:', E)