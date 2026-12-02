################################################################
# Descrição: Elaborar um programa que leia 15 elementos reais  #
#            para uma matriz A de uma dimensão do tipo vetor.  #
#            Construir uma matriz B de mesmo tipo e dimensão,  #
#            observando a seguinte lei de formação: "todo      #
#            elemento da matriz A que possuir índice par deve  #
#            ter seu elemento dividido por 2; caso contrário,  #
#            o elemento da matriz A deve ser multiplicado por  #
#            1.5". Apresentar os elementos da matriz B.        #
# Parâmetros de entrada: 15 números reais (matriz A).          #
# Valores de saída:      os 15 elementos da matriz B: índice   #
#                        par (0, 2, 4...) = A dividido por 2;  #
#                        índice ímpar = A vezes 1.5.           #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

a = []
b = []
for i in range(15):
    a.append(float(input("elemento " + str(i + 1) + ": ")))
for i in range(15):
    if i % 2 == 0:
        b.append(a[i] / 2)
    else:
        b.append(a[i] * 1.5)
for valor in b:
    print(valor)
