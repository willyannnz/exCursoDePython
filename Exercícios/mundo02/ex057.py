sexo = str(input('Digite o seu sexo: [M,F] ')).strip().upper()[0]
while sexo not in 'mMfF':
    sexo = input('Dados inválidos. Por favor, informe seu sexo novamente:  ').strip().upper()[0]
print(f'Sexo {sexo} registrado com sucesso!')