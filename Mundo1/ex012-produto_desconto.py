from formatacoes import *

caixa_simples("Calculando desconto de um produto")

desconto = int(input("De quanto é o desconto? "))

produto = int(input("\nQual o valor do produto? R$"))

desconto_aplicado =  produto - (produto * desconto / 100)

linha_grande()


print(f"Um produto de R${produto} com desconto de {desconto}% sairá por R${desconto_aplicado}")
