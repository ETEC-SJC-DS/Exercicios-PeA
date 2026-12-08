################################################################
# Descrição: Escrever um programa que leia duas matrizes A e B #
#            do tipo vetor com elementos do tipo STRING, sendo #
#            a matriz A com 10 elementos e a matriz B com 15   #
#            elementos. Construir uma matriz C, sendo essa a   #
#            junção das matrizes A e B. Desta forma, a matriz  #
#            C deve ter a capacidade de armazenar 25           #
#            elementos. Apresentar os elementos da matriz C,   #
#            em ordem decrescente.                             #
# Parâmetros de entrada: 10 textos para a matriz A e 15 textos #
#                        para a matriz B.                      #
# Valores de saída:      Os 25 elementos da matriz C em ordem  #
#                        decrescente.                          #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = [input("a: ") for i in range(10)]
b = [input("b: ") for i in range(15)]
c = a + b

print("c:", sorted(c, key=str.lower, reverse=True))
