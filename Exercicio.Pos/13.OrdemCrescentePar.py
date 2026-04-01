#Faça um programa que leia um numero inteiro positivo par ´ N e imprima todos os numeros 
#pares de 0 ate N em ordem crescente.

N = int(input("Digite um número inteiro positivo par: "))

while N <= 0 or N % 2 != 0:
    print("Número inválido. Por favor, digite um número inteiro positivo par: ")
    N = int(input())

print("Números pares de 0 até", N, "em ordem crescente são:")

zero = 0

while zero <= N:
    print(zero)
    zero += 2
