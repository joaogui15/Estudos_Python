#Faça um programa que simula o lançamento de dois dados, d1 e d2, n vezes, e tem como
#saída o numero de cada dado e a relação entre eles ( ˜ >,<,=) de cada lançamento.

import random

#Recebendo o número de lançamentos do usuário
n = int(input('Digite o número de lançamentos dos dados: '))

for _ in range(n):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)

    if d1 > d2:
        relacao = '>'
    elif d1 < d2:
        relacao = '<'
    else:
        relacao = '='

    print(f"Dado 1: {d1}, Dado 2: {d2}, Relação: {relacao}")