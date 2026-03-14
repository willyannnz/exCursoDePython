lista = []
par = []
impar = []
print('-='*30)

for n in range(0,8):
    num = int(input('Digite um número inteiro: '))
    if num % 2 == 0:
        par.append(num)
    else:
        impar.append(num)
par.sort()
lista.append(par[:])
par.clear()
impar.sort()
lista.append(impar[:])
impar.clear()
print(f'A lista de números pares é {lista[0]} ', end='')
print(f'e a de números impares é {lista[1]}.')
