masc = fem = maior = 0
while True:
    print('-'*20)
    print('CADASTRE UMA PESSOA')
    print('-' * 20)
    idade = int(input('Idade: '))
    if idade > 18:
        maior += 1
    sexo = str(input('Sexo [M/F] ')).strip().upper()[0]
    if sexo == 'M':
        masc += 1
    elif sexo == 'F':
        fem += 1
    else:
        sexo = input('Digite seu sexo novamente: ').strip().upper()[0]
        if sexo == 'M':
            masc += 1
        elif sexo == 'F':
            fem += 1
    print('-' * 20)
    opção = input('Quer continuar? [S/N]').strip().upper()
    if opção == 'N':
        break
print(f'Total de pessoas com mais de 18 anos: {maior}')
print(f'Ao todo temos {masc} homens cadastrados.')
print(f'E temos {fem} mulheres cadastradas.')