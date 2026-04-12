#Faça um programa que leia um numero inteiro positivo ímpar N e imprima todos os 
#numeros ímpares de 1 até N em ordem decrescente.

N = int(input("Digite um número inteiro positivo ímpar: "))

while N <= 0 or N % 2 == 0:
    print("Número inválido. Por favor, digite um número inteiro positivo ímpar: ")
    N = int(input())

print("Números ímpares de", N, " até 1 em ordem decrescente são:")

while 1 <= N:
    print(N)
    N -= 2