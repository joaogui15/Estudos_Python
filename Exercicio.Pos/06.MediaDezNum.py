#Faça um programa que leia 10 inteiros e imprima sua media


#Variável soma para armazenar a soma dos valores digitados.
soma = 0

#Loop for para que digite 10 valores.
for i in range(10):
    #Dentro do loop, o usuário digita um valor e convertê-lo para um número inteiro.
    valor = int(input("Digite um valor inteiro: "))

    #Adiciona o valor digitado à variável soma.
    soma += valor

#Calcula a média dividindo a soma total pelos 10 valores.
media = soma / 10

#Imprime o resultado da média dos valores digitados.
print("A média dos valores digitados é:", media)