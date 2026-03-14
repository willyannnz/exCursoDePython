def ficha(jogador='<desconhecido>', gols=0):     
    print(f'O jogador {jogador} fez {gols} gol(s) no campeonato.')


# Programa Principal
nome_jogador = str(input("Nome do Jogador: ")).strip()
num_gols = str(input("Número de Gols: "))

if num_gols.isnumeric():
    num_gols = int(num_gols)
else:
    num_gols = 0

if nome_jogador == '':
    # Se o nome estiver vazio, chama a função passando só os gols.
    # O Python usará o valor padrão para o nome.
    ficha(gols=num_gols)
else:
    # Se o nome foi preenchido, chama a função com os dois valores.
    ficha(nome_jogador, num_gols)