'''Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista. No final, mostre:
A) Quantas pessoas foram cadastradas. 
B) Uma listagem com as pessoas mais pesadas.
C) Uma listagem com as pessoas mais leves.'''



temp = []
principal = []
maior = menor = 0

while True:
    temp.append(str(input('Nome: ')))
    temp.append(float(input('Peso: ')))
    if len(principal) == 0:
        maior = menor = temp[1]
    else:
        if temp[1] > maior:
            maior = temp[1]
        if temp[1] < menor:
            menor = temp[1]

    principal.append(temp[:])
    temp.clear()
    resp = str(input('Quer comtinuar? [S/N]'))
    if resp in 'Nn':
        break

print(f'Os dados foram {principal}')
print(f'Foram cadastrados {len(principal)} pessoas.')
for p in principal:
    print(f'{p[0]}', end=' ')
print()
print(f'O maior peso foi de {maior}kg.')
for p in principal:
    if p[1] == maior:
        print(f'{p[0]}')
print(f'O menor peso foi de {menor}kg. Peso de', end='')
for p in principal:
    if p[1] == menor:
        print(f'{p[0]}')
print('<< ENCERRADO >>')