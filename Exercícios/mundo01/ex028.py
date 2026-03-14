from random import randint
from time import sleep

computador= randint(0, 5)  # Escolhe um número aleatório entre 0 e 5
print('-=-' * 20)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=-' * 20)
jogador = int(input('Em que número eu pensei? '))  # O jogador tenta adivinhar o número
print('PROCESSANDO...')
sleep(2)  # Pausa de 2 segundos para aumentar a expectativa
# e o jogador tenta adivinhar qual é esse número. Se o jogador acertar, uma mensagem de parabéns é exibida,
if jogador == computador:
    print('Parabéns! Você acertou!')
else:
    print(f'Você errou! Eu pensei no número {computador}, e não no {jogador}.')
# O código acima é um jogo simples onde o computador escolhe um número aleatório entre 0 e 5,