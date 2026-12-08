################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B #
#            de uma dimensão do tipo vetor com dez elementos   #
#            inteiros cada. Construir uma matriz C de mesmo    #
#            tipo e dimensão que seja formada pela soma dos    #
#            quadrados de cada elemento correspondente das     #
#            matrizes A e B. Apresentar a matriz C em ordem    #
#            decrescente.                                      #
# Parâmetros de entrada: 10 valores inteiros para a matriz A e #
#                        10 valores inteiros para a matriz B.  #
# Valores de saída:      Os 10 elementos da matriz C em ordem  #
#                        decrescente.                          #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = [int(input("a: ")) for i in range(10)]
b = [int(input("b: ")) for i in range(10)]
c = [a[i] ** 2 + b[i] ** 2 for i in range(10)]

print("c:", sorted(c, reverse=True))
