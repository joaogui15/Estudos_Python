#Faça um programa que conte quantos numeros primos existem entre a e b,
#onde a e b sao numeros informados pelo usuario.

print("Digite dois números inteiros para definir o intervalo [a, b]:")
a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))

contador = 0

for numero in range(a, b + 1):
    if numero > 1:  # Números menores ou iguais a 1 não são primos
        primo = True
        for divisor in range(2, numero//2 + 1): 
            if numero % divisor == 0:
                primo = False
                break
        if primo:
            print(f"{numero} é um número primo.")
            contador += 1

print(f"Existem {contador} números primos entre {a} e {b}.")