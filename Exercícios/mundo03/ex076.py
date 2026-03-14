listagem = ('Lápis', 1.75,
            'Caneta', 1.00,
            'Borracha', 3.25,
            'Carne(Kg)', 37.90,
            'Creme de Cabelo', 8.99,
            'Shampoo', 4.99,
            'Condicionador', 6.90)
print('-' * 40)
print('LISTAGEM DE PREÇOS')
for pos in range(0, len(listagem)):
    if pos % 2 == 0:
        print(f'{listagem[pos]:.<30}', end='')
    else:
        print(f'R${listagem[pos]:>7.2f}')
print('-' * 40)
