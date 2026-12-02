################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma #
#            dimensão com dez elementos numéricos inteiros.    #
#            Apresentar o total de elementos ímpares           #
#            existentes na matriz e o percentual do valor      #
#            total de números ímpares em relação à quantidade  #
#            total de elementos armazenados na matriz.         #
# Parâmetros de entrada: 10 números inteiros (matriz A).       #
# Valores de saída:      o total de elementos ímpares e o      #
#                        percentual (ímpares / 10 x 100).      #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = []
for i in range(10):
    a.append(int(input("elemento " + str(i + 1) + ": ")))
impares = 0
for valor in a:
    if valor % 2 != 0:
        impares = impares + 1
percentual = impares / len(a) * 100
print("total de ímpares:", impares)
print("percentual de ímpares:", percentual, "%")
