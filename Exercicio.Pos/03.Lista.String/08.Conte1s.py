#Fac ̧a um programa que conte o numero de 1’s que aparecem em um string. 
#Exemplo: 0011001 -> 3

#Lendo a string do usuário
string = input("Digite uma string: ")

#Contando o número de '1's na string
contador = string.count('1')
print(f"O número de '1's na string é: {contador}")