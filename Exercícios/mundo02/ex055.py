#Maior e Menor da sequência.
maior = 0
menor = 0
for p in range(1,6):
    peso = float(input(f'Qual o peso da {p}ª pessoa? '))
    if peso == 1:
        maior = peso
        menor = peso
    else:
        if peso >= maior:
            maior = peso
        if peso <= menor:
            menor = peso
print(f'O maior peso da sequência é {maior}kg.')
print(f'O menor peso da sequência é {menor}kg.')