# Uma das coisas mais comuns de ocorrer com quem está começando a programar
# é criar códigos longos, bagunçados e confusos.

# Agora pode parecer bobagem usar isso, mas a medida que seus programas forem 
# ficando enormes, complexos e difíceis, é altamente recomendável que você vá 
# comentando seu código

# Comentar ajuda a entender códigos longos e ajuda a futuramente otimizar

# Recebe dados do usuário
var1 = float( input("Digite um numero: ") )
var2 = float( input("Digite outro numero: ") )

# Imprime o resultado das operações direto na função print
print('Soma:             ', var1,'+',var2,' = ' , var1+var2)
print('Subtração:        ', var1,'-',var2,' = ' , var1-var2)
print('Multiplicação:    ', var1,'*',var2,' = ' , var1*var2)
print('Divisão:          ', var1,'/',var2,' = ' , var1/var2)
print('Exponenciação:    ', var1,'**',var2,' = ', var1**var2)
print('Resto da divisão: ', var1,'%',var2,' = ' , var1%var2)