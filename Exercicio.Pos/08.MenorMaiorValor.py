#Escreva um programa que leia 10 numeros e escreva o menor valor lido e o maior valorlido

#Variáveis para armazenar o menor e maior valor.
menor = float('inf')  # Inicializa com infinito positivo para garantir que qualquer número seja menor.
maior = float('-inf') # Inicializa com infinito negativo para garantir que qualquer número seja maior.

#Loop for para solicitar ao usuário que digite 10 valores.
for i in range(10):
    
    #Dentro do loop, o usuário digita um valor e convertê-lo para um número
    valor = int(input("Digite um valor: "))

    #Verifica se o valor digitado é menor que o menor valor armazenado.
    if valor < menor:
        menor = valor  # Atualiza o menor valor.

    #Verifica se o valor digitado é maior que o maior valor armazenado.
    if valor > maior:
        maior = valor  # Atualiza o maior valor.

#Após o loop, imprime o menor e maior valor lido.
print("O menor valor digitado é:", menor)
print("O maior valor digitado é:", maior)