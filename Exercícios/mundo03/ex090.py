aluno = {}

aluno['nome'] = input('Nome: ')
aluno['media']= float(input(f'Média de {aluno['nome']}: '))

print('-='*30)

print(f'Nome é igual a {aluno['nome']}')
print(f'Média é igual a {aluno['media']}')
if aluno['media'] >= 6:
    print('A situação é igual a aprovado(a)!')
else:
    print('A situação é igual a reprovado(a)!')


