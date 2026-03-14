while True:
    print('-'*35)
    n = int(input('Quer ver tabuada de qual valor? '))
    print('-' * 35)
    if n < 0:
        break
    for c in range(1,11):
        print(f'{n} x {c} = {n*c}')
print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')



