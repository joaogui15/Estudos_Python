#Faça um programa que calcule e mostre a soma dos 50 primeiros numeros pares

#Variável soma para armazenar o resultado.
soma = 0

#Loop for para calcular os 50 primeiros números pares.
for i in range(51):
    #Calcula o número par usando a fórmula 2*i e adiciona à variável soma.
    par = 2 * i
    soma += par

#Após o loop, o resultado da soma dos 50 primeiros números pares.
print("A soma dos 50 primeiros números pares é:", soma)