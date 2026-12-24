from formatacoes import *


conversao_real = {
    1: 5.66,
    2: 6.08,
    3: 1
}

moedas = {
    1: "USD",
    2: "EUR",
    3: "BRL"
}


caixa_simples("Conversor de Moedas")

pergunta1 = int(input('''
Qual moeda você deseja converter?
    Dolar (1)  Euro (2)  Real (3)
'''))

linha_grande()

pergunta2 = int(input('''
Converter para:
     Dolar (1)  Euro (2)  Real (3)
'''))

linha_grande()

qtd = float(input("Qual o valor? "))

linha_grande()

resultado = (qtd * conversao_real[pergunta1] / conversao_real[pergunta2])


print(f'\n{qtd} {moedas[pergunta1]} = {resultado:.2f} {moedas[pergunta2]}')
