#Tabuada v2.0
print('-=-'*15)
print('='*18,'TABUADA','='*18)
num = int(input('Digite um número para ver sua tabuada: '))
for c in range(1, 11):
    print(f'{num} x {c:2} = {num*c}')
print('-=-'*15)