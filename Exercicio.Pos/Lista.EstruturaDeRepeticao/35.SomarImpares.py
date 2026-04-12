#Faça um programa que some os numeros impares contidos em um intervalo definido pelo usuario. 
#O usuário define o valor inicial do intervalo e o valor final deste intervalo e o programa deve somar todos os numeros
#ímpares contidos neste intervalo. Caso o usuário digite um intervalo invalido (começando por um valor maior que o valor
#final) deve ser escrito uma mensagem de erro na tela, “Intervalo de valores invalido” e o programa termina. 
#Exemplo de tela de saída: Digite o valor inicial e valor final: 5 10
#Soma dos ´ımpares neste intervalo: 21

#Recebendo o valor inicial e final do intervalo do usuário
Valor_inicial = int(input('Digite o valor inicial do intervalo: '))
Valor_final = int(input('Digite o valor final do intervalo: '))

#Verificando se o intervalo é válido
if Valor_inicial > Valor_final:
    print('Intervalo de valores invalido')
else:
    soma_impares = 0
    for i in range(Valor_inicial, Valor_final + 1):
        if i % 2 != 0:  # Verificando se o número é ímpar
            soma_impares += i

    print(f'Soma dos ímpares neste intervalo: {soma_impares}')