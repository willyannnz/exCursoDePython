num = []
while True:
    valor = int(input('Digite um valor: '))
    if valor not in num:
        num.append(valor)
        print('Valor adicionado com sucesso...')
    else:
        print('Valor duplicado! Não vou adicionar.')
    opção = input('Quer continuar? [S/N] ').strip().upper()[0]
    if opção in 'N':
        break
num.sort()
print(f'Esses são os valores digitados: ', num)

