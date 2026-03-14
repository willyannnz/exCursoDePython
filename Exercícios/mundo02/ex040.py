nota1=float(input('Primeira Nota: '))
nota2=float(input('Segunda Nota: '))
média=(nota1+nota2)/2
print(f'Tirando {nota1:.1f} e {nota2:.1f}, a média do aluno é {média:.1f}')
if 7>média>=5:
    print('O aluno está em RECUPERAÇÃO.')
elif média<5:
    print('O aluno esta reprovado.')
else:
    print('O aluno está aprovado.')

