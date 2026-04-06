#Escreva um programa completo que permita a qualquer aluno introduzir, pelo teclado, uma sequencia arbitrária 
#de notas (válidas no intervalo de 10 a 20) e que mostre na tela, como resultado, a correspondente 
# media aritmética. O número de notas com que o aluno pretenda efetuar o calculo não será fornecido ao programa, 
# o qual terminará quando for introduzido um valor que nao seja válido como nota de aprovação.

# Variaveis para armazenar a soma das notas e a quantidade de notas
soma_notas = 0
quantidade_notas = 0

while True:
    # Recebendo a nota do aluno
    nota = float(input('Digite uma nota (entre 10 e 20) ou um valor fora desse intervalo para finalizar: ') )

    # Verificando se a nota é válida
    if 10 <= nota <= 20:
        soma_notas += nota
        quantidade_notas += 1
    else:
        break

# Calculando a média aritmética
if quantidade_notas > 0:
    media = soma_notas / quantidade_notas
    print('A média aritmética das notas é: ', media)
else:
    print('Nenhuma nota válida foi introduzida.')
