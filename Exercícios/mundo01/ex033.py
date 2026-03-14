a=int(input('Primeiro valor: '))
b=int(input('Segundo valor: '))
c=int(input('Terceiro valor: '))
#Verifica qual é o maior valor entre os três números fornecidos pelo usuário
if a > b and a > c:
    print(f'O maior valor é {a}.')
elif b > a and b > c:
    print(f'O maior valor é {b}.')
else:
    print(f'O maior valor é {c}.')

# Verifica qual é o menor valor entre os três números fornecidos pelo usuário

if a < b and a < c:
    print(f'O menor valor é {a}.')
elif b < a and b < c:
    print(f'O menor valor é {b}.')
else:
    print(f'O menor valor é {c}.')