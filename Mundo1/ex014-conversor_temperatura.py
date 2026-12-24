from formatacoes import *


caixa_simples("Conversão de Temperaturas")

medidas = {
    1: "Celsius",
    2: "Kelvin",
    3: "fahrenheit" 
}

conversao = {
    # mesmo valor
    (1, 1): lambda t: t,
    (2, 2): lambda t: t,
    (3, 3): lambda t: t,

    #celsius
    (1, 2): lambda c: c + 273.15,
    (1, 3): lambda c: (c * 1.8) + 32,

    #kelvin
    (2, 1): lambda k: k - 273.15,
    (2, 3): lambda k: ((k -273.15) * 1.8) + 32,

    #fahrenheit
    (3, 1): lambda f: (f - 32) / 1.8,
    (3, 2): lambda f: ((f - 32) / 1.8) + 273.15
}


pergunta1 = int(input('''
Informe a medida que você quer converter
    Celsius (1)  Kelvin (2)  Fahrenheit (3)
'''))

pergunta2 = int(input('''
Converter para:
    Celsius (1)  Kelvin (2)  Fahrenheit (3)
'''))

valor = float(input(f"\nDigite  a temperatura em {medidas[pergunta1]}: "))

resultado = conversao[(pergunta1, pergunta2)] (valor)

print(f"\n{valor} {medidas[pergunta1]} equivalem a {resultado: .2f} {medidas[pergunta2]}")
