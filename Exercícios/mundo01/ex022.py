nome=str(input('Qual é o seu nome completo? ')).strip()
# O código lê o nome completo de uma pessoa e faz algumas análises sobre ele.
print(f'Analisando seu nome...\n Seu nome em MAIÚSCULAS É: {nome.upper()}.\n Seu nome em minúsculas é : {nome.lower()}.\n Seu nome tem ao todo {len(nome)-nome.count(" ")} letras.\n Seu primeiro nome é {nome.split()[0]} e ele tem {len(nome.split()[0])} letras.')
# Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último nome separadamente.