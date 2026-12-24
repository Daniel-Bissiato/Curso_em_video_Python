from formatacoes import *


caixa_simples("Calculo Aluguel de Carros")

dias = int(input("Insira quantos dias o carro ficou alugado: "))

km = float(input("\nInsira quantos km o carro rodou: "))


resultado = (dias * 60) + (km * 0.15)


linha_grande()

print(f"{" " * 18}O veículo foi alugado por {dias} dias e rodou {km}km\n\n{" " * 20}Será necessário pagar R${resultado}")
