opção = ''
número = 0
digitou = 0
média = 0
while opção != 'n':
    número = int(input('Digite um número: '))
    opção = str(input('Quer continuar? [S/N] ')).lower().strip()[0]
    média += número
    digitou += 1
média = média/digitou
print(f'Você digitou {digitou} números e a média foi {média}')
