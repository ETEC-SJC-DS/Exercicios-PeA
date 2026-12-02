################################################################
# Descrição: Escrever um programa que possibilite calcular a   #
#            área total em metros de uma residência com os     #
#            cômodos sala, cozinha, banheiro, dois quartos,    #
#            área de serviço, quintal, garagem, entre outros   #
#            que podem ser fornecidos ao programa. O programa  #
#            deve solicitar a entrada do nome, da largura e do #
#            comprimento de um determinado cômodo. Em seguida, #
#            deve apresentar a área do cômodo lido e também    #
#            uma mensagem solicitando ao usuário a confirmação #
#            de continuar calculando novos cômodos. Caso o     #
#            usuário responda "NÃO", o programa deve           #
#            apresentar o valor total acumulado da área        #
#            residencial.                                      #
# Parâmetros de entrada: nome, largura e comprimento de cada   #
#                        cômodo e a resposta sobre continuar.  #
# Valores de saída:      a área de cada cômodo (largura x      #
#                        comprimento) e a área total           #
#                        acumulada, em m².                     #
# Autor:                 Nicolas Alexandre de Santana Freitas  #
################################################################

total = 0
resposta = "sim"
while resposta != "não" and resposta != "nao":
    nome = input("nome do cômodo: ")
    largura = float(input("largura em metros: "))
    comprimento = float(input("comprimento em metros: "))
    area = largura * comprimento
    total = total + area
    print("área de", nome, ":", area, "m²")
    resposta = input("deseja continuar calculando novos cômodos? (sim/não): ").lower()
print("área total da residência:", total, "m²")
