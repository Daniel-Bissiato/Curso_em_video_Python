from formatacoes import *


caixa_simples('Converter Metros em CM ou MM ou vice-versa')


medidas = {
    1: 1,
    2: 100,
    3: 1000
}

nomes = {
    1: 'Metros',
    2: 'Centímetros',
    3: 'Milímetros'
}


pergunta1 = int(input('''
Que tipo de medida gostaria de converter?
    Metros (1)  CM (2)  MM (3)
'''))

pergunta2 = int(input('''
Converter para?
    Metros (1)  CM (2)  MM (3)
'''))

qnt = float(input('Quantos seriam? '))


linha_grande()


resultado = qnt * medidas[pergunta2] / medidas[pergunta1]

print(f'{qnt} {nomes[pergunta1]} = {resultado} {nomes[pergunta2]}')
