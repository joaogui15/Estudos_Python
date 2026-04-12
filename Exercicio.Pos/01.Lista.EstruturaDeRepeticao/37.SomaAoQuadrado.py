#Escreve um programa que verifique quais numeros entre 1000 e 9999 (inclusive) possuem a propriedade seguinte: 
#a soma dos dois d ́ıgitos de mais baixa ordem com os dois dıgitos de mais alta ordem elevada ao quadrado e igual ao
#próprio numero. Por exemplo,  para o inteiro 3025, temos que: 30 + 25 = 55; 55^2 = 3025


for numero in range(1000, 10000):
    # Separar os dígitos
    digitos = str(numero)
    d1 = int(digitos[0])  # Dígito de mais alta ordem
    d2 = int(digitos[1])  # Segundo dígito
    d3 = int(digitos[2])  # Terceiro dígito
    d4 = int(digitos[3])  # Dígito de mais baixa ordem

    # Calcular a soma dos dígitos de mais baixa ordem e mais alta ordem
    soma = (d1 * 10 + d2) + (d3 * 10 + d4)

    # Verificar se a soma elevada ao quadrado é igual ao número
    if soma ** 2 == numero:
        print(numero)
