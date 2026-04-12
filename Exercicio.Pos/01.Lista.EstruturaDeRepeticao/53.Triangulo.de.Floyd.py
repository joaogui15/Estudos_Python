#Escreva um programa que leia um numero inteiro positivo  ́ n e em seguida imprima n
#linhas do chamado Triangulo de Floyd.

n = int(input("Digite um número inteiro positivo: "))

contador = 1
for i in range(1, n + 1): 
    for j in range(i): # Imprime os números da linha atual, o número de elementos é igual ao número da linha
        print(contador, end=' ')
        contador += 1
    print()  # Pula para a próxima linha após imprimir os números da linha atual