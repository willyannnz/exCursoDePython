pessoas = {'nome': 'Willyan', 'idade':19, 'sexo':'Masculino'}
print(f'O {pessoas['nome']} tem {pessoas['idade']} anos.')

pessoas['nome'] = 'Willyan Alves' # substituir um dicionario
del pessoas['sexo'] # excluir um dicionario
pessoas['peso'] = 72 # adiciona um novo dicionario
for k in pessoas.keys():
    print(k)

for k in pessoas.values():
    print(k)

for k, v in pessoas.items():
    print(f'{k} = {v}')

galera=[]
galera.append(pessoas) # adiciona os dicionarios dentro de uma lista