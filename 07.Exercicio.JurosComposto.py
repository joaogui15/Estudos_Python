# Exercício 01:
# criar um programa envolvendo a poupança.
# Pergunte o valor inicial investido na poupança, a rentabilidade mensal, 
# quantos meses o cliente deseja deixar o dinheiro investido e mostrar o valor 
# final na conta do cliente do banco.

# Vf = Vi * (1+i)^n
 
# Valor inicial aplicado
vi = float( input('Valor inicial: ') )

# Rentabilidade mensagem, em %
i = float ( input('Rentabilidade mensal (%): ') )

# Transformando a porcentagem em valor numérico
i = i / 100

# Tempo de investimento
m = int( input('Meses que vai deixar rendendo: ') )

vf = vi * (1+i)**m

print('Valor apos ',m,' meses: R$ ',vf) 


# Dizer o valor inicial que ele deve investir, para ao final de 'm' meses 
# ele tenha um valor 'vf', supondo que este dinheiro esteja rendendo uma 
# rentabilidade 'i' mensal, em porcentagem esse 'i'.


# Valor final desejado
vf = float( input('Valor final desejado: ') )

# Rentabilidade mensagem, em %
i = float ( input('Rentabilidade mensal (%): ') )

# Transformando a porcentagem em valor numérico
i = i / 100

# Tempo de investimento
m = int( input('Meses que vai deixar rendendo: ') )

vi = vf / ((1+i)**m)

print('Valor apos ',m,' meses: R$ ',vi) 