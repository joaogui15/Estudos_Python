#Faça um programa que leia um numero inteiro positivo N e imprima todos os numeros
#naturais de 0 até N em ordem decrescente.

N = int(input("Digite um número inteiro positivo: "))

while N <= 0:
    print("Número inválido. Por favor, digite um número inteiro positivo: ")
    N = int(input())

print("Números naturais de", N, "até 0 em ordem decrescente:")

for i in range(N, -1, -1):
    print(i)