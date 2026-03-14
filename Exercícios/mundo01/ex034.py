salario=float(input('Qual é o salário do funcionário? '))
if salario <= 1250:
    aumento = salario * 0.10  # Aumento de 10% para salários até R$1250
    print(f'O novo salário com aumento de 10% é R${salario + aumento:.2f}.')
else:
    aumento = salario * 0.15  # Aumento de 15% para salários acima de R$1250
    print(f'O novo salário com aumento de 15% é R${salario + aumento:.2f}.')