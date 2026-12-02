################################################################
# Descrição: Elaborar um programa que leia 20 elementos        #
#            (valores reais) para temperaturas em graus        #
#            Celsius e armazene esses valores em uma matriz A  #
#            de uma dimensão. O programa ao final deve         #
#            apresentar a menor, a maior e a média das         #
#            temperaturas lidas.                               #
# Parâmetros de entrada: 20 temperaturas em graus Celsius.     #
# Valores de saída:      a menor, a maior e a média das 20     #
#                        temperaturas lidas.                   #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = []
for i in range(20):
    a.append(float(input("temperatura " + str(i + 1) + ": ")))
print("menor:", min(a))
print("maior:", max(a))
print("média:", sum(a) / len(a))
