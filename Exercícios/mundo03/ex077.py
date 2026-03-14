palavras = ('abacate', 'elefante', 'origami', 'urubu', 'igreja', 'oceano', 'amizade', 'uva', 'enigma', 'ideia')
for p in palavras:
    print(f'\nNa palavra \033[31m{p.upper()}\033[0m temos ', end='')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(f'\033[33m {letra.upper()} \033[0m', end='')