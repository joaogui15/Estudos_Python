#Escreva um programa para calcular o valor da serie, para 5 termos. 
#S = 0 + 1/2! + 2/4! + 3/6! + ...

#Calculando o valor da série S
S = 0
fatorial = 1  # Variável para calcular o fatorial

for i in range(5):
    if i > 0:
        fatorial *= (2 * i) * (2 * i - 1)  # Calcula o fatorial de 2i
    S += i / fatorial  # Adiciona o termo i/(2i)! à soma

print('O valor de S é:', f'{S:.8f}')