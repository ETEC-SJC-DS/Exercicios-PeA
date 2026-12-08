################################################################
# Descrição: Construir um programa que leia 15 elementos       #
#            numéricos inteiros em uma matriz A de uma         #
#            dimensão do tipo vetor. Construir uma matriz B de #
#            mesmo tipo e dimensão, em que cada elemento seja  #
#            o fatorial do elemento correspondente armazenado  #
#            na matriz A. Apresentar os elementos da matriz B  #
#            ordenados de forma crescente.                     #
# Parâmetros de entrada: 15 valores inteiros não negativos.    #
# Valores de saída:      Os 15 elementos da matriz B           #
#                        (fatoriais) em ordem crescente.       #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

from math import factorial

a = [int(input("a: ")) for i in range(15)]
b = [factorial(x) for x in a]

print("b:", sorted(b))
