#Exercício Numero 01:
#criar um programa em Python que pede o preço original de um produto e dá 20% de desconto

# Valor original do produto
valor_original = float( input("Valor original: R$ ") )

# Exibindo tudo
print('Valor original:     R$', valor_original)
print('Desconto ganho:     R$', valor_original * 0.2)
print('Valor com desconto: R$', valor_original * 0.8)


#Exercício Numero 02:
#Crie um script em Python que pergunte o preço original 
#e o desconto que deve ser concedido.

# Valor original do produto
valor_original = float( input("Valor original: R$ ") )

# Desconto concedido
desconto = float( input("Desconto (em %) para esse produto: ") )

# Transformando a porcentagem em número decimal
desconto = desconto / 100

# Exibindo tudo
print('Valor original:     R$', valor_original)
print('Desconto ganho:     R$', valor_original * desconto)
print('Valor com desconto: R$', valor_original * (1-desconto) )