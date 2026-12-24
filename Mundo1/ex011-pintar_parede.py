from formatacoes import *

caixa_simples("Quantidade de litros de tinta para pintar uma parede")

altura = float(input("Informe em M a altura da sua parede: "))

largura = float(input("\nInforme em M a largura da sua parede: "))

area = largura * altura

litro_tinta = altura / 2

linha_grande()

print(f"Para pintar uma parde {largura}x{altura} você vai precisa de {litro_tinta} litros de tinta para pintar uma parede de {area}m²")
