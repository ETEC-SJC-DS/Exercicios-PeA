################################################################
# Descrição: Construir um programa que leia uma matriz A de    #
#            uma dimensão do tipo vetor com 30 elementos do    #
#            tipo inteiro. Ao final do programa, apresentar a  #
#            quantidade de valores pares e ímpares existentes  #
#            na referida matriz.                               #
# Parâmetros de entrada: 30 valores inteiros.                  #
# Valores de saída:      Quantidade de valores pares e         #
#                        quantidade de valores ímpares da      #
#                        matriz A.                             #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = [int(input("a: ")) for i in range(30)]
pares = len([x for x in a if x % 2 == 0])

print("pares:", pares)
print("ímpares:", 30 - pares)
