galera = []
dado = []
mai = men = 0
while True:
    nome = str(input('Nome: ')).capitalize().strip()
    dado.append(nome)
    dado.append(float(input('Peso: ')))
    if len(galera) == 0:
        mai = men = dado[1]
    else:
        if dado[1] > mai:
            mai = dado[1]
        if dado[1] < men:
            men = dado[1]
    galera.append(dado[:])
    dado.clear()
    opção = str(input('Deseja continuar: [S/N] ')).upper()[0]
    if 'N' in opção:
        break
print('-='*30)
print(f'Ao todo você cadastrou {len(galera)} pessoas.')
print(f'O maior peso foi de {mai}kg. Peso de ',end='')
for p in galera:
    if p[1] == mai:
        print(f'[{p[0]}]',end='')
print(f'O menor peso foi de {men}kg. Peso de ',end='')
print()
for p in galera:
    if p[1] == men:
        print(f'[{p[0]}]',end='')
print()