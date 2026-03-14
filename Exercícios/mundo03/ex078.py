num = []
for n in range(0, 6):
    num.append(int(input(f'Digite um número para a posição {n}: ')))
    if n == 0:
        mai = men = num[n]
    else:
        if num[n] > mai:
            mai = num[n]
        if num[n] < men:
            men = num[n]
print('-='*30)
print(f'Você digitou os valores: {num}')
print(f'O maior valor digitado foi {mai} nas posições ',end='')
for i, v in enumerate(num):
    if v == mai:
        print(f'{i}...', end='')
print(f'\nO menor valor digitado foi: {men} nas posições ',end='')
for i, v in enumerate(num):
    if v == men:
        print(f'{i}...', end='')
