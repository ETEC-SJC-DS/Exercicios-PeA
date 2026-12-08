################################################################
# Descrição: Escrever um programa que leia 25 elementos        #
#            (valores reais) para temperaturas em graus        #
#            Celsius e armazene esses valores em uma matriz A  #
#            de uma dimensão do tipo vetor. Construir uma      #
#            matriz B de mesmo tipo e dimensão, em que cada    #
#            elemento da matriz B deve ser a conversão da      #
#            temperatura em graus Fahrenheit do elemento       #
#            correspondente da matriz A. Apresentar os         #
#            elementos das matrizes A e B.                     #
# Parâmetros de entrada: 25 valores reais (temperaturas em     #
#                        Celsius).                             #
# Valores de saída:      Os 25 elementos da matriz A (Celsius) #
#                        e os 25 elementos da matriz B         #
#                        (Fahrenheit).                         #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = [float(input("a: ")) for i in range(25)]
b = [x * 9 / 5 + 32 for x in a]

print("a:", a)
print("b:", b)
