#Faça um programa que peça ao usuario para digitar 10 valores e some-os.


#Variável soma para armazenar o resultado da soma dos valores.
soma = 0
#Loop for para solicitar ao usuário que digite 10 valores.
for i in range(10):
    #Dentro do loop, o usuário digita um valor e convertê-lo para um número inteiro.
    valor = int(input("Digite um valor: "))
    #Adiciona o valor digitado à variável soma.
    soma += valor
#Após o loop, imprime o resultado da soma dos valores.
print("A soma dos valores digitados é:", soma)