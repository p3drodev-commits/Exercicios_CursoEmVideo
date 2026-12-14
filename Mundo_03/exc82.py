# Crie um programa que vai ler vários números e colocar em uma lista. 
# Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. 
# Ao final, mostre o conteúdo das três listas geradas.


valores = []
pares = []
ímpares = []   

while True:
    valor = int(input('Digite um valor: '))
    valores.append(valor)
    if valor % 2 == 0:
        pares.append(valor)
    else:
        ímpares.append(valor)
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break

print(f'Valores digitados: {valores}')
print(f'Valores pares: {pares}')
print(f'Valores ímpares: {ímpares}')