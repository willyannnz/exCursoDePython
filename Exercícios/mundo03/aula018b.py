galera = list()
dado = list()
for c in range (0,3):
    nome = str(input('Nome: ')).capitalize()
    dado.append(nome)
    dado.append(int(input('Idade: ')))
    galera.append(dado[:])
    dado.clear()
print(galera)