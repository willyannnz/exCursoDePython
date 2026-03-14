from Curso_Python.Exercícios.mundo03.uteis import numeros

num = int(input("Digite um valor: "))
fat = numeros.fatorial(num)
dub = numeros.dobro(num)
trip = numeros.triplo(num)

print(f'O fatorial de {num} é {fat}')
print(f'O dobro de {num} é {dub}')
print(f'O triplo de {num} é {trip}')