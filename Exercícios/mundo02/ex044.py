print('='*10,'LOJA WILLYAN','='*10)
compra = float(input('Preço das compras: R$'))
print('FORMAS DE PAGAMENTO\n[1] à vista dinheiro/cheque\n[2] à vista cartão\n[3] 2x no cartão\n[4] 3x ou mais no cartão')
opção=int(input('Qual é a opção? '))
if opção == 1:
    desconto = compra*0.10
    valor = compra - desconto
    print(f'Pagando à vista o valor da compra fica R${valor:.2f}.')
elif opção == 2:
    desconto = compra * 0.05
    valor = compra - desconto
    print(f'Pagando à vista no cartão o valor da compra fica R${valor:.2f}.')
elif opção == 3:
    print(f'Pagando em até 2x no cartão o valor da compra fica R${compra:.2f}.')
elif opção == 4:
    juros=compra*0.20
    valor = compra + juros
    print(f'Pagando em 3x ou mais no cartão o valor da compra fica R${valor:.2f}.')
else:
    print('Essa opção não existe.')