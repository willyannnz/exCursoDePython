def escreva(texto):
    print('-'*20)
    print(f'  {texto.upper().strip()}')
    print('-'*20)


texto = str(input('Digite um titulo: '))
escreva(texto)