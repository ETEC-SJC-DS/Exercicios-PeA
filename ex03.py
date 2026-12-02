################################################################
# Descrição: Elaborar um programa que leia sucessivamente      #
#            valores numéricos e apresente no final o          #
#            somatório, a média e o total de valores lidos. O  #
#            programa deve ler os valores enquanto o usuário   #
#            estiver fornecendo valores positivos. Ou seja, o  #
#            programa deve parar quando o usuário fornece um   #
#            valor negativo (menor que zero).                  #
# Parâmetros de entrada: valores numéricos digitados pelo      #
#                        usuário, até que um valor negativo    #
#                        seja informado.                       #
# Valores de saída:      o somatório, a média e o total de     #
#                        valores lidos, sem contar o valor     #
#                        negativo que encerra a leitura.       #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

soma = 0
quantidade = 0
valor = float(input("digite um valor: "))
while valor >= 0:
    soma = soma + valor
    quantidade = quantidade + 1
    valor = float(input("digite um valor: "))
media = 0
if quantidade > 0:
    media = soma / quantidade
print("somatório:", soma)
print("média:", media)
print("total de valores lidos:", quantidade)
