from formatacoes import *


caixa_simples('Lendo duas notas de um aluno é fazendo sua média')


nota1 = float(input('\nInsira a primeira nota: '))

nota2 = float(input('\nInsira a segunda nota: '))


print(f'\nA média das duas notas é: {(nota1 + nota2) / 2:2.f}')
