#Faça um programa que leia um numero inteiro positivo n e
#calcule a soma dos n primeiros numeros naturais.

N = int(input("Digite um número inteiro positivo: "))

while N <= 0:
    print("Número inválido. Por favor, digite um número inteiro positivo: ")
    N = int(input())

soma = 0
for i in range(N + 1):
    soma += i
print("A soma dos", N, "primeiros números naturais é:", soma)