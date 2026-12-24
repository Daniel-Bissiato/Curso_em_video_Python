from formatacoes import *

caixa_simples("Reajuste Salarial")

salario = float(input("Qual o salario atual? R$"))

p = int(input("\nEm quantos % irá mudar? %"))

aumento_desconto = int(input('''
Será um aumento ou um desconto?
    Aumento (1)  Desconto (2)
'''))

linha_grande()

if aumento_desconto == 1:
    print(f"O funcionário teve um aumento de {p}%, agora seu salário saiu de R${salario} e foi  para R${salario + (salario * p / 100)}")
elif aumento_desconto == 2:
    print(f"O funcionário teve um desconto de {p}%, agora seu salário saiu de R${salario} e foi  para R$${salario - (salario * p / 100)}")
