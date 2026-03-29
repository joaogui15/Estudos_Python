#Faça um programa que leia um numero inteiro N e depois imprima os N primeiros
#numeros naturais ımpares.

#Digite um número inteiro N.
N = int(input("Digite um número inteiro N: "))

#Loop for para os N primeiros números naturais ímpares.
for i in range(N):
    
    #Calcula o número ímpar usando a fórmula 2*i + 1 e imprime o resultado.
    impar = 2 * i + 1
    print(impar)