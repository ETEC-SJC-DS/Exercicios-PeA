################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma #
#            dimensão com dez elementos inteiros. Construir    #
#            uma matriz C de duas dimensões com três colunas,  #
#            sendo a primeira coluna da matriz C formada pelos #
#            elementos da matriz A somados com 5, a segunda    #
#            coluna seja formada pelo valor do cálculo da      #
#            fatorial de cada elemento correspondente da       #
#            matriz A e a terceira e última coluna pelos       #
#            quadrados dos elementos correspondentes da matriz #
#            A. Apresentar a matriz C.                         #
# Parâmetros de entrada: 10 valores inteiros não negativos.    #
# Valores de saída:      Matriz C com 10 linhas e 3 colunas:   #
#                        elemento + 5, fatorial e quadrado.    #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

from math import factorial

a = [int(input("a: ")) for i in range(10)]
c = [[x + 5, factorial(x), x ** 2] for x in a]

for linha in c:
    print(linha)
