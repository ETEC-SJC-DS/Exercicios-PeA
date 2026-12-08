################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma #
#            dimensão com seis elementos do tipo real.         #
#            Construir uma matriz B, em que cada posição de    #
#            índice ímpar da matriz B deve ser atribuída com   #
#            um elemento de índice par existente na matriz A e #
#            cada posição de índice par da matriz B deve ser   #
#            atribuída com um elemento de índice ímpar         #
#            existente na matriz A. Apresentar os elementos    #
#            das duas matrizes.                                #
# Parâmetros de entrada: 6 valores reais.                      #
# Valores de saída:      Os 6 elementos da matriz A e os 6     #
#                        elementos da matriz B.                #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = [float(input("a: ")) for i in range(6)]
b = [a[1], a[0], a[3], a[2], a[5], a[4]]

print("a:", a)
print("b:", b)
