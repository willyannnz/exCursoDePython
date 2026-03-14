print('-=-'*10)
n1 = int(input('Digite o primeiro valor: '))
n2 = int(input('Digite o segundo valor: '))
print('-=-'*10)
opção = 0

while opção != 5:
    print('='*6,'MENU','='*6)
    print('[1] Somar')
    print('[2] Multiplicar')
    print('[3] Maior')
    print('[4] Novos números')
    print('[5] Sair/Encerrar o programa.')
    opção = int(input('>>>>> Qual é a sua opção? '))

    if opção == 1:
        soma = n1 + n2
        print(f'\nA soma de {n1} e {n2} é {soma}. \n')

    elif opção == 2:
        multiplicação= n1 * n2
        print(f'\nA multiplicação de {n1} e {n2} é {multiplicação}. \n')

    elif opção == 3:
        if n1 > n2:
            print(f'\nO maior número entre {n1} e {n2} é {n1}. \n')
        if n1 < n2:
            print(f'\nO maior número entre {n1} e {n2} é {n2}. \n')

    elif opção == 4:
        n1 = int(input('Digite o novo primeiro valor: '))
        n2 = int(input('Digite o novo segundo valor: '))

    elif opção == 5:
        print('\nFinalizando...\n')

    else:
        print('\nOpção incorreta!\nPor favor, digite novamente!\n')

print('-=-'*10)
print('\nPrograma encerrado, até breve!\n')
print('-=-'*10)






