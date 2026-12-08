################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B #
#            do tipo vetor com 15 elementos inteiros cada.     #
#            Construir duas outras matrizes C e D de mesmo     #
#            tipo. Cada elemento da matriz C deve ser o        #
#            somatório do elemento correspondente da matriz A, #
#            e cada elemento da matriz D deve ser o fatorial   #
#            do elemento correspondente da matriz B. Em        #
#            seguida construir uma matriz E, que deve conter a #
#            diferença dos elementos das matrizes C e D com a  #
#            soma dos elementos das matrizes A e B. Apresentar #
#            os elementos da matriz E em ordem crescente.      #
# Parâmetros de entrada: 15 valores inteiros não negativos     #
#                        para a matriz A e 15 para a matriz B. #
# Valores de saída:      Os 15 elementos da matriz E em ordem  #
#                        crescente.                            #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

from math import factorial

a = [int(input("a: ")) for i in range(15)]
b = [int(input("b: ")) for i in range(15)]
c = [sum(range(x + 1)) for x in a]
d = [factorial(x) for x in b]
e = [(c[i] - d[i]) - (a[i] + b[i]) for i in range(15)]

print("e:", sorted(e))
