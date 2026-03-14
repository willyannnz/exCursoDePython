from datetime import date
atual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = atual - nasc

while True:

    sexo = str(input('Digite o seu sexo\n(Feminino ou Masculino): ')).lower().strip()
    print('Quem nasceu em {} tem {} anos em {}'.format(nasc, idade, atual))
    if idade == 18 and sexo == 'masculino':
        print('Você tem que se alistar IMEDIATAMENTE!')
    elif idade < 18 and sexo == 'masculino':
        saldo = 18 - idade
        print('Ainda faltam {} anos para o alistamento'.format(saldo))
        ano = atual + saldo
        print('Seu alistamento será em {}'.format(ano))
    elif idade > 18 and sexo == 'masculino':
        saldo = idade - 18
        print('Você já deveria ter se alistado há {} anos'.format(saldo))
        ano = atual - saldo
        print('Seu alistamento foi em {}'.format(ano))
    elif sexo == 'feminino':
        print('Seu alistamento não é obrigatório.')

    
    
    else:
        print('A algo errado!\nDigite sua idade e sexo novamente:')

