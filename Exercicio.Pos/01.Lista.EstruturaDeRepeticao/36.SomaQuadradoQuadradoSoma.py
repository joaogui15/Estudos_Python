#Faça um programa que calcule a diferença entre a soma dos quadrados dos primeiros 100 numeros naturais 
#e o quadrado da soma. 
#Ex: A soma dos quadrados dos dez primeiros numeros naturais é 1^2 + 2^2 + ... + 10^2 = 385
#O quadrado da soma dos dez primeiros numeros naturais é (1 + 2 + ... + 10)^2 = 55^2 = 3025
#A diferença entre a soma dos quadrados dos dez primeiros numeros naturais e o quadrado da soma é 3025-385 = 2640.

#Primeira forma de calcular a diferença:
#Calculando a soma dos quadrados dos primeiros 100 números naturais
soma_quadrados = sum(i ** 2 for i in range(1, 101))

#Calculando o quadrado da soma dos primeiros 100 números naturais
soma = sum(i for i in range(1, 101))
quadrado_soma = soma ** 2

#Calculando a diferença entre o quadrado da soma e a soma dos quadrados
diferenca1 = quadrado_soma - soma_quadrados

print(f"A diferença entre o quadrado da soma e a soma dos quadrados dos primeiros 100 números naturais é: {diferenca1}")

#Segunda forma de calcular a diferença:

#Calculando a diferença usando as fórmulas para a soma dos quadrados e o quadrado da soma
n = 100
soma_quadrados = n * (n + 1) * (2 * n + 1) // 6 
quadrado_soma = (n**2 * (n + 1)**2) // 4 
diferenca2 = quadrado_soma - soma_quadrados

print(f"A diferença entre o quadrado da soma e a soma dos quadrados dos primeiros 100 números naturais é: {diferenca2}")