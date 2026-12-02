################################################################
# Descrição: Elaborar um programa que apresente resultado      #
#            inteiro da divisão de dois números quaisquer      #
#            representando o dividendo e o divisor da divisão  #
#            a ser processada. Sugestão: para a elaboração do  #
#            programa, não utilize o operador aritmético de    #
#            divisão com quociente inteiro. Use uma solução    #
#            baseada em laço de repetição. O programa deve     #
#            apresentar como resultado (quociente) quantas     #
#            vezes o divisor cabe no dividendo.                #
# Parâmetros de entrada: o dividendo e o divisor.              #
# Valores de saída:      o quociente inteiro, ou seja, quantas #
#                        vezes o divisor cabe no dividendo.    #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

dividendo = int(input("dividendo: "))
divisor = int(input("divisor: "))
if divisor <= 0 or dividendo < 0:
    print("informe um dividendo maior ou igual a zero e um divisor maior que zero")
else:
    quociente = 0
    while dividendo >= divisor:
        dividendo = dividendo - divisor
        quociente = quociente + 1
    print("quociente:", quociente)
