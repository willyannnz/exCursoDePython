soma = soma3c = mai = 0
matriz = [ [0, 0, 0], [0, 0, 0], [0, 0, 0] ]
for l in range(0,3):
    for c in range(0,3):
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]: '))
        if matriz[l][c] % 2 == 0:
            soma += matriz[l][c]
        if matriz[l][2]:
            soma3c += matriz[l][2]
        if matriz[1][0]:
            mai = matriz[1][0]
        if matriz [1][1]:
            if matriz [1][1] > mai:
                mai = matriz [1][1]
            if matriz [1][2] > mai:
                mai = matriz [1][2]



print('-='*30)

for l in range(0,3):
    for c in range(0,3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()
print('-='*30)
print(f'A soma dos valores pares é {soma}')
print(f'A soma dos valores da terceira coluna é {soma3c}')
print(f'O maior valor da segunda linha é {mai}')

