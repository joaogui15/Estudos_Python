#Faça um programa que calcule e escreva o valor de S:
#1/1 + 3/2 + 5/3 + 7/4 + ... + 99/50

#Calculando o valor de S
S = 0
for i in range(1, 51):
    numerador = 2 * i - 1  # O numerador é a sequência de números ímpares: 1, 3, 5, ...
    denominador = i         # O denominador é a sequência de números naturais: 1, 2, 3, ...
    S += numerador / denominador

print(f"O valor de S é: {S}")