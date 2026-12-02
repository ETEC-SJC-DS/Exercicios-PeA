################################################################
# Descrição: Elaborar um programa que apresente os resultados  #
#            das potências do valor de base 3, elevado a um    #
#            expoente que varie do valor 0 até o valor 15. O   #
#            programa deve apresentar os valores 1, 3, 9, 27,  #
#            ... 14348907. Sugestão: leve em consideração as   #
#            definições matemáticas do cálculo de potência, em #
#            que qualquer valor numérico diferente de zero     #
#            elevado a zero é 1, e todo valor numérico elevado #
#            a 1 é ele próprio. Não use em hipótese nenhuma o  #
#            operador aritmético de exponenciação. Resolva o   #
#            problema com a técnica de laço – no braço.        #
# Parâmetros de entrada: nenhum.                               #
# Valores de saída:      as potências de 3 com expoente de 0 a #
#                        15: 1, 3, 9, 27, 81, 243, 729, 2187,  #
#                        6561, 19683, 59049, 177147, 531441,   #
#                        1594323, 4782969, 14348907.           #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

base = 3
resultado = 1
for expoente in range(16):
    print(base, "elevado a", expoente, "=", resultado)
    resultado = resultado * base
