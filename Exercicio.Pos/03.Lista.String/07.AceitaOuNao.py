#Ler nome, sexo e idade. Se sexo for feminino e idade menor que 25, 
#imprime o nome da pessoa e a palavra “ACEITA”, caso contrario imprimir “N  ́ AO ACEITA”.

#Lendo os dados do usuário
nome = input("Digite seu nome: ")
sexo = input("Digite seu sexo (M/F): ")
idade = int(input("Digite sua idade: "))

#Verificando as condições
if sexo.upper() == 'F' and idade < 25:
    print(f"{nome} ACEITA")
else:
    print(f"{nome} NÃO ACEITA")