lista = []

while True:
    n = int(input('Digite um número (0 para sair): '))
    if n == 0:
        break  # Sai do loop se o número for 0

    lista.append(n)

print('-' * 30)  # Apenas para separar a saída
print(f'Foram digitados {len(lista)} números.')

# Passo 1: Ordena a lista
lista.sort(reverse=True)

# Passo 2: Imprime a lista já ordenada
print(f'A lista em ordem decrescente é: {lista}')

# Verificação feita APÓS o loop, de forma simples e direta
if 5 in lista:
    print('O valor 5 FAZ PARTE da lista.')
else:
    print('O valor 5 NÃO foi encontrado na lista.')