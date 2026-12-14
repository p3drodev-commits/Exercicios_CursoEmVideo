''' Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma lista única que mantenha separados os valores pares e ímpares.
 No final, mostre os valores pares e ímpares em ordem crescente.'''


valor = []
pares = []
ímpares = []

for i in range(7):
    n = int(input(f'Digite o {i+1}º valor: '))
    valor.append(n)
    if n % 2 == 0:
        pares.append(n)
    else:
        ímpares.append(n)

pares.sort()
ímpares.sort()

print(f'Os valores pares são: {pares}')
print(f'Os valores ímpares são: {ímpares}')