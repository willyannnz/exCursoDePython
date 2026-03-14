casa=float(input('Qual valor da casa: R$'))
salario=float(input('Qual salario do comprador? R$'))
anos=int(input('Quantos anos de financiamento?'))
prestação=casa/(anos*12)
mínimo=salario*30/100
print(f'Para pagar uma casa de R${casa:.2f} em {anos}anos',end='')
print(f' a prestação será de R${prestação:.2f}')
if prestação<=mínimo:
    print('Empréstimo pode ser CONCEDIDO')
else:
    print('Empréstimo NEGADO')