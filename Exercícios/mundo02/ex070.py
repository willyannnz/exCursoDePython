total = cont = menor = 0
produto = ''
print('-'*20)
print('LOJA SUPER BARATÃO')
print('-'*20)

primeira_vez = True

while True:
    nome = input('Nome do produto: ')
    valor = float(input('Preço: R$'))

    if valor > 1000:
        cont += 1

    if primeira_vez or valor < menor:
        menor = valor
        produto = nome
        primeira_vez = False

    total += valor
    opção = input('Quer continuar? [S/N] ').strip().upper()[0]
    if opção == 'N':
        break

print('-'*10,'FIM DO PROGRAMA','-'*10)
print(f'O total da compra foi: R${total:.2f}.')
if cont == 0:
    print('Temos nenhum produto custando acima de R$1000.')
elif cont > 0:
    print(f'Temos {cont} produto custando acima de R$1000.')
print(f'O produto mais barato foi {produto} que custa R${menor:.2f}.')
print('-' * 20)


