#Em Matematica, o número harmônico designado por H(n) define-se como sendo a soma da serie harmonica:
#H(n) = 1 + 1/2 + 1/3 + 1/4 + ... + 1/n
#Faça um programa que leia um valor n inteiro e positivo e apresente o valor de H(n)

#Recebendo o valor de n do usuário
n = int(input('Digite um valor inteiro e positivo para n: ') )

while n <= 0:
    print('Por favor, digite um valor inteiro e positivo para n:')
    n = int(input() )

#Calculando o número harmônico H(n)
Harmonico = 0
for i in range(1, n + 1):
    Harmonico += 1 / i

print('O valor de H(', n ,') é:', Harmonico)