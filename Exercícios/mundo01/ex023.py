num =int(input('Informe um número: '))
u=num//1%10
d=num//10%10
print('Analisando o número {}'.format(num))
print(f'Unidade: {u}')
print(f'Dezena: {d}')
print(f'Centena: {num//100%10}')