núm = (
    int(input('Digite um número: ')),
    int(input('Digite outro número: ')),
    int(input('Digite mais um número: ')),
    int(input('Digite o último número: '))
    )
print(f'Você digitou os valores: {núm}.')
if 9 in núm:
    print(f'O valor 9 apareceu {núm.count(9)} vezes.')
else:
    print('O número 9 não apareceu nenhuma vez.')
if 3 in núm:
    print(f'O valor 3 está na {núm.index(3)+1}ª posição.')
else:
    print('O número 3 não apareceu nenhuma vez.')
print('Os valores pares digitados foram: ', end='')
for n in núm:
    if n % 2 == 0:
        print(n, end=' ') 
