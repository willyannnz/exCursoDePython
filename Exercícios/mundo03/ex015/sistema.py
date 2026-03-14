from Curso_Python.Exercícios.mundo03.ex015.lib.arquivo import *
from Curso_Python.Exercícios.mundo03.ex015.lib.interface import *

arq = 'cursoemvideo.txt'

if not  arquivoExiste(arq):
    criarArquivo(arq)

while True:
    resposta = menu([
        'Ver pessoas cadastradas',
        'Cadastrar nova pessoa',
        'Sair do Sistema'
    ]
    )
    if resposta == 1:
        cabeçalho('Opção 1')
        # Opção de listar o conteúdo de um arquivo!
        lerArquivo(arq)
    elif resposta == 2:
        cabeçalho('NOVO CADASTRO')
        # Opção de cadastrar uma nova pessoa!
        nome = str(input('Nome: ')).strip()
        idade = leiaInt('Idade: ')
        cadastrar(arq, nome, idade)
    elif resposta == 3:
        cabeçalho('Saindo do sistema...Até logo!')
        break
    else:
        print('Erro digite uma opção válida!')