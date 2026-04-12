#Faça um programa que calcule o terno pitagorico a, b, c, para o qual a+b+c = 1000. 
#Um terno pitagorico é um conjunto de três números naturais, a, b, c, para a qual, a^2 + b^2 = c^2
#Por exemplo, 3^2 + 4^2 = 9 + 16 = 25 = 5^2

for a in range(1, 1000):
    #O valor de b deve ser maior ou igual a 'a' para evitar repetições e menor que 1000 - a para garantir que c seja positivo
    for b in range(a, 1000 - a):
        c = 1000 - a - b #Calcula o valor de c com base na soma total de 1000
        if a**2 + b**2 == c**2: 
            print(f"Terno pitagórico encontrado: a={a}, b={b}, c={c}")
            break 
    else:        
        continue
    break 