#Faça um programa que leia 10 inteiros positivos, ignorando não positivos, e imprima sua 
#média.

#Variável soma para armazenar a soma dos valores digitados.
soma = 0

#Variável contador para contar quantos valores positivos foram digitados.
contador = 0

#Loop for para solicitar ao usuário que digite 10 valores.
for i in range(10):
    #Dentro do loop, o usuário digita um valor.
    valor = int(input("Digite um valor inteiro positivo: "))
    #Verifica se o valor é positivo.
    if valor > 0:
        #Adiciona o valor à variável soma e incrementa o contador.
        soma += valor
        contador += 1
    else:
        #Se não for positivo, exibe uma mensagem informando que o valor foi ignorado.
        print("Valor ignorado. Por favor, digite um número inteiro positivo.")

#Após o loop, verifica se o contador é maior que 0 para evitar divisão por zero.
if contador > 0:
    #Calcula a média dividindo a soma total pelos valores positivos digitados.
    media = soma / contador

    #Imprime o resultado da média dos valores positivos digitados.
    print("A média dos valores positivos digitados é:", media)
else:
    #Se nenhum valor positivo foi digitado, exibe uma mensagem informando que a média não pode ser calculada.
    print("Nenhum valor positivo foi digitado. A média não pode ser calculada.")