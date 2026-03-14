soma = digit = 0
while True:
    n = int(input('Digite um número inteiro (999 para parar): '))
    if n == 999:
        break
    digit += 1
    soma += n
print(f'Foram digitados {digit} números e a soma deles é {soma}.')