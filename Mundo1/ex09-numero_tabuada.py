from formatacoes import *


caixa_simples("Informar um número e mostrar a tabuada dele")

numero = int(input("Digite um n° para ver a tabuada dele: "))

linha_grande()

for valor in range(1, 11):
    print(f"{numero} X {valor} = { numero * valor }")

linha_grande()
