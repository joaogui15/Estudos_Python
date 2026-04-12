#Escreva um programa que substitui as ocorrencias de um caractere 0 em uma string por outro caractere 1.


#Lendo a string do usuário
string = input("Digite uma string: ")

#Substituindo os caracteres '0' por '1'
string_substituida = string.replace('0', '1')

#Imprimindo a string resultante
print(f"A string após a substituição é: {string_substituida}")