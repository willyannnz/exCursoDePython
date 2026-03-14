# Lista principal que vai guardar os dados de todos os alunos
ficha = []

# Loop para coletar os dados
while True:
    nome = input('Nome: ').strip()
    n1 = float(input('Nota 1: '))
    n2 = float(input('Nota 2: '))
    media = (n1 + n2) / 2

    # Adiciona uma lista com [nome, nota1, nota2, media] à ficha principal
    ficha.append([nome, n1, n2, media])

    # Pergunta se o usuário quer continuar
    cont = input('Quer continuar? [S/N] ').strip().upper()[0]
    if 'N' in cont:
        break

# Exibição do boletim resumido
print('-=' * 30)
print(f'{"Nº":<4}{"NOME":<10}{"MÉDIA":>8}')
print('-' * 26)
for i, aluno in enumerate(ficha):
    # i é o índice (0, 1, 2...), aluno[0] é o nome, aluno[3] é a média
    print(f'{i:<4}{aluno[0]:<10}{aluno[3]:>8.1f}')
print('-' * 26)

# Loop para mostrar as notas individuais
while True:
    # O número que o usuário digita corresponde ao índice 'i' da tabela acima
    opc = int(input('Mostrar notas de qual aluno? (999 interrompe): '))

    if opc == 999:
        print('FINALIZANDO...')
        break

    # Verifica se o índice digitado pelo usuário é válido
    if 0 <= opc < len(ficha):
        # Acessa os dados do aluno usando o índice 'opc'
        nome_aluno = ficha[opc][0]
        nota1_aluno = ficha[opc][1]
        nota2_aluno = ficha[opc][2]
        print(f'Notas de {nome_aluno} são {nota1_aluno} e {nota2_aluno}')
    else:
        print('Opção inválida. Tente novamente.')

print('<<< VOLTE SEMPRE >>>')