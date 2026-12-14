'''# Faça um programa que leia um número qualquer e mostre o seu fatorial. Exemplo:

5! = 5 x 4 x 3 x 2 x 1 = 120'''

num = int(input('Digite um número inteiro: '))

fatorial = 1
contador = num

while contador > 1:
    fatorial *= contador
    contador -= 1

print(f'O fatorial de {num} é {fatorial}')