from datetime import date
def voto(anoNascimento):
    anoAtual = date.today().year
    idade = anoAtual - anoNascimento
    if idade < 16:
        situacao = "NÃO VOTA"
    elif (16 <= idade < 18) or (idade > 65):
        situacao = "OPCIONAL"
    else:
        situacao = "VOTO OBRIGATÓRIO"
    return idade, situacao


print('-'*30)
nasc = int(input('Em que ano você nasceu? '))
idade, situacao = voto(nasc)
print(f'Com {idade} anos: {situacao}')

