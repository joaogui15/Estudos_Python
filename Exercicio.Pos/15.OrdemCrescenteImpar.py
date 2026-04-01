#Faça um programa que leia um numero inteiro positivo ímpar N e 
#imprima todos os numeros ímpares de 0 até N em ordem crescente.

N = int(input("Digite um número inteiro positivo ímpar: "))

while N <= 0 or N % 2 == 0:
    print("Número inválido. Por favor, digite um número inteiro positivo ímpar: ")
    N = int(input())

print("Números ímpares de 1 até", N, "em ordem crescente são:")

Num1 = 1

while Num1 <= N:
    print(Num1)
    Num1 += 2