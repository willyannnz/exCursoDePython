"""
Resumo dos códigos da Aula 21 do Curso de Python - Funções (Parte 2)
Professor Gustavo Guanabara
"""

# --- PARTE 1: DOCSTRINGS E PARÂMETROS OPCIONAIS ---

def somar(a=0, b=0, c=0):
    """
    Soma até três valores e imprime o resultado na tela.
    :param a: o primeiro valor. (opcional, padrão 0)
    :param b: o segundo valor. (opcional, padrão 0)
    :param c: o terceiro valor. (opcional, padrão 0)
    :return: Sem retorno.
    """
    s = a + b + c
    print(f'A soma vale {s}.')


# --- Exemplo de uso de Parâmetros Opcionais e Docstrings ---
print('--- Exemplo 1: Chamadas com Parâmetros Opcionais ---')
somar(3, 2, 5)  # Chama a função com todos os parâmetros
somar(8, 4)     # Chama a função com 2 parâmetros (c = 0 por padrão)
somar(2)        # Chama a função com 1 parâmetro (b = 0, c = 0 por padrão)
somar()         # Chama a função sem parâmetros (todos = 0 por padrão)

print('\n--- Exemplo 2: Usando a Docstring com help() ---')
help(somar)


# --- PARTE 2: ESCOPO DE VARIÁVEIS ---

# Variável 'a' criada no escopo global (acessível em todo o código)
a = 5

def escopo_local_global():
    # Variável 'a' no escopo local desta função
    # (ela não é a mesma variável 'a' global)
    a = 8
    b = 10 # Variável 'b' é local a esta função
    print(f'Dentro da função: a vale {a} e b vale {b}.')


def forcar_escopo_global():
    # Usando 'global' para modificar a variável 'a' do escopo global
    global a
    a = 8
    print(f'Dentro da função (com "global"): a vale {a}.')


# --- Exemplo de uso de Escopo ---
print('\n--- Exemplo 3: Escopo de Variáveis ---')
print(f'No escopo global: a vale {a}.')
escopo_local_global()
# Após a chamada, 'a' global não foi alterada
print(f'No escopo global (após a função local): a ainda vale {a}.')

print('\n--- Exemplo 4: Forçando Escopo Global ---')
forcar_escopo_global()
# Após a chamada, 'a' global foi alterada
print(f'No escopo global (após forçar global): a agora vale {a}.')
# A linha abaixo geraria um erro, pois a variável 'b' não existe fora da sua função
# print(f'No escopo global: b vale {b}')


# --- PARTE 3: RETORNO DE VALORES ---

def somar_retorno(a=0, b=0, c=0):
    """
    Soma até três valores e retorna o resultado.
    :param a: o primeiro valor.
    :param b: o segundo valor.
    :param c: o terceiro valor.
    :return: A soma dos valores a, b e c.
    """
    s = a + b + c
    return s


# --- Exemplo de uso de Retorno de Valores ---
print('\n--- Exemplo 5: Retornando Valores ---')

# O valor retornado é armazenado em variáveis
r1 = somar_retorno(3, 2, 5)
r2 = somar_retorno(1, 7)
r3 = somar_retorno(4)

print(f'Os resultados das somas foram: {r1}, {r2} e {r3}.')

# Você pode usar o valor retornado diretamente em outras operações
print(f'A soma de r1 e r2 é: {somar_retorno(r1, r2)}')