def area(largura, comprimento):
    a = largura * comprimento
    print(f'A área de um terreno com {largura}m x {comprimento}m é de {a}m².')
def lin():
    print('-'*20)


#programa principal
lin()
print('CONTROLE DE TERRENOS')
lin()
while True:
    l = float(input('Largura(m): '))
    c = float(input('Comprimento(m): '))
    area(l,c)
    print()
    opc = input('Deseja continuar? [S/N] ').upper()[0]
    if opc == 'N':
        print('<<< FINALIZANDO >>>')
        break
    else:
        lin()

