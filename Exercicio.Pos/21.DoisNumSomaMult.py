#Faça um programa que receba dois numeros. Calcule e mostre:
#A soma dos numeros pares desse intervalo de numeros, incluindo os numeros digitados;
#A multiplicacao dos numeros impares desse intervalo, incluindo os digitados.

# Recebendo os numeros
num1 = int(input('Digite o primeiro numero: ') )
num2 = int(input('Digite o segundo numero: ') )

# Variaveis para armazenar a soma dos pares e a multiplicacao dos impares
soma_pares = 0
mult_impares = 1

# Verificando o intervalo de numeros
for i in range(num1, num2 + 1):
    if i % 2 == 0:  # Verificando se o numero é par
        soma_pares += i
    else:  # Se não for par, é impar
        mult_impares *= i

# Mostrando os resultados
print('Soma dos numeros pares: ', soma_pares)
print('Multiplicacao dos numeros impares: ', mult_impares)