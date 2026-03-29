#Faca um algoritmo utilizando o comando while que mostra uma contagem regressiva
#na tela, iniciando em 10 e terminando em 0. Mostrar uma mensagem “FIM!” apos a ´
#contagem.

#Definir o contador em 10, para iniciar a contagem regressiva. 
contador = 10

#O loop while continua enquanto o contador for maior ou igual a 0. 
while contador >= 0:
    # Dentro do loop, o valor do contador é impresso e depois decrementado em 1. 
    print(contador)
    contador -= 1
# Após o loop, a mensagem "FIM!" é exibida.
print("FIM!")