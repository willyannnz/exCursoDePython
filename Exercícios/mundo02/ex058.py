from random import randint

computador = randint(0,10)
tentativa = 1
print('Sou seu computador... Acabei de pensar em um número de 0 a 10.\nSerá que você consegue adivinhar qual foi? ')
usuario = int(input('Adivinhe o número que eu estou pensando: '))

while usuario != computador:
        if usuario > computador:
            usuario = int(input('Menos... tente novamente '))
        elif usuario < computador:
            usuario = int(input('Mais... tente novamente '))
        tentativa += 1
print(f'Acertou com {tentativa} tentativas. Parabéns!')