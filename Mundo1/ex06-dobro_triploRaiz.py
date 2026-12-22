from formatacoes import *


caixa_simples('Mostrar o Dobro, o Triplo ou a Raiz de um número (ou todos)')


pergunta = int(input('''
Que tipo de conta você gostaria de fazer?  Raiz(1)  Dobro(2)  Triplo(3)  todas(4): '''))

numero = int(input('\nQual n° você gostaria de saber sobre? '))


linha_grande()


if pergunta == 1:
    print(f'A Raiz de {numero} é: {numero ** (1/2):.2f}')

elif pergunta == 2:
    print(f'O Dobro de {numero} é: {numero * 2}')

elif pergunta == 3:
    print(f'O Triplo de {numero} é: {numero * 3}')

elif pergunta == 4:
    print(f'O resultado do dobro de  é: {numero * 2}, o Triplo é: {numero * 3} e a Raiz: {numero ** (1/2):.2f}')
