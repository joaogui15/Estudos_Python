#Faça programas para calcular as seguintes sequencias: 
#1 + 2 + 3 + 4 + 5 + ... + n
#1 − 2 + 3 − 4 + 5 + ... + (2n − 1)
#1 + 3 + 5 + 7 + ... + (2n − 1)

#Recebendo o valor de n do usuário
n = int(input('Digite um valor inteiro e positivo para n: ') )

while n <= 0:
    print('Por favor, digite um valor inteiro e positivo para n:')
    n = int(input() )

#Calculando a primeira sequência: 1 + 2 + 3 + ... + n
#A soma dos n primeiros números naturais é uma P.A. dada pela fórmula: S = n(n + 1) / 2
soma_primeira = 1/2 * n * (n + 1)
print('O valor da primeira sequência é: ', soma_primeira)

#Calculando a segunda sequência: 1 − 2 + 3 − 4 + ... + (2n − 1), 
#cada termo pode ser representado por cn​=(n+1)(−1)^n
soma_segunda = 0
for i in range(n):
    cn = (i + 1) * (-1) ** i
    soma_segunda += cn

print("O valor da segunda sequência é: ", soma_segunda)

#Calculando a terceira sequência: 1 + 3 + 5 + ... + (2n − 1),
#A soma dos n primeiros números ímpares é igual a n^2
soma_terceira = n ** 2

print("O valor da terceira sequência é: ", soma_terceira)