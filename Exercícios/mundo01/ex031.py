dist=float(input('Qual é a distância da sua viagem em km? '))
if dist <= 200:
    preco = dist * 0.50  # Preço por km para distâncias até 200 km
else:
    preco = dist * 0.45  # Preço por km para distâncias acima de 200 km
print(f'O preço da sua passagem é de R${preco:.2f}.')  # Exibe o preço da passagem formatado com duas casas decimais