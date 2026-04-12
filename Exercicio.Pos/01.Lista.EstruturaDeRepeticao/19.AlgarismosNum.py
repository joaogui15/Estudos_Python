#Escreva um algoritmo que leia um numero inteiro entre 100 e 999 e 
#imprima na saída cada um dos algarismos que compoem o numero.

numero = int(input("Digite um número inteiro entre 100 e 999: "))

while numero < 100 or numero > 999:
    print("Número inválido. Por favor, digite um número inteiro entre 100 e 999: ")
    numero = int(input())

centena = numero // 100
dezena = (numero % 100) // 10
unidade = numero % 10  

print("Algarismos do número", numero, "são:")
print("Centena:", centena)
print("Dezena:", dezena)
print("Unidade:", unidade)