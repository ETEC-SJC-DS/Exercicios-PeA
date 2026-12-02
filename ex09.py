################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B #
#            de uma dimensão com 12 elementos. A matriz A deve #
#            aceitar apenas a entrada de valores divisíveis    #
#            por 2 ou 3, enquanto a matriz B deve aceitar      #
#            apenas a entrada de valores que não sejam         #
#            múltiplos de 5. A entrada das matrizes deve ser   #
#            validada pelo programa e não pelo usuário.        #
#            Construir uma matriz C que seja o resultado da    #
#            junção das matrizes A e B, de forma que contenha  #
#            24 elementos. Apresentar os elementos da matriz   #
#            C.                                                #
# Parâmetros de entrada: 12 valores para a matriz A e 12       #
#                        valores para a matriz B, validados    #
#                        pelo programa.                        #
# Valores de saída:      os 24 elementos da matriz C: os 12 de #
#                        A seguidos dos 12 de B.               #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = []
b = []
while len(a) < 12:
    valor = int(input("valor para a (divisível por 2 ou 3): "))
    if valor % 2 == 0 or valor % 3 == 0:
        a.append(valor)
    else:
        print("valor inválido")
while len(b) < 12:
    valor = int(input("valor para b (não múltiplo de 5): "))
    if valor % 5 != 0:
        b.append(valor)
    else:
        print("valor inválido")
c = a + b
for valor in c:
    print(valor)
