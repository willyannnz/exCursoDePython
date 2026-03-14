cont = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis',
    'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze',
    'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito',
    'dezenove', 'vinte')

while True:
    num = int(input('Digite um número inteiro de 0 a 20: '))
    if 0 <= num <= 20:
        print(f'Você digitou o número {cont[num]}.')
        opção = input('Quer continuar? [S/N] ').strip().upper()[0]
        if opção == 'N':
            break
    else:
        print('Tente novamente. ', end='')
print('Programa encerrado. Volte Sempre!')