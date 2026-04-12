#Ler uma sequencia de numeros inteiros e determinar se eles sao pares ou nao. 
#Deverá ser informado o numero de dados lidos e numero de valores pares. 
#O processo termina quando for digitado o numero 1000. 

contador_total = 0
contador_pares = 0
while True:
    numero = int(input("Digite um número inteiro (ou 1000 para encerrar): "))
    
    if numero == 1000:
        break
    
    contador_total += 1
    
    if numero % 2 == 0:
        contador_pares += 1


print("Número total de dados lidos:", contador_total)
print("Número de valores pares:", contador_pares)