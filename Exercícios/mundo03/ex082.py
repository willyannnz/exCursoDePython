lista = []
par = []
impar = []

print('-='*30)

while True:
    n = int(input('Digite um número (Ou 0 para Encerrar): '))
    if n == 0:
        break
    lista.append(n)
    if n % 2 == 0:
        par.append(n)
    else:
        impar.append(n)
lista.sort()
impar.sort()
par.sort()
print('-='*30)
print(f'A ordem da lista digitada é: {lista}')
print(f'Os valores ímpares digitados nessa lista são: {impar}') 
print(f'Os valores pares digitados nessa lista são: {par}')
print('-='*30)




