'''Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla.
 Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.'''


import random

numeros = tuple(random.randint(1,100) for n in range(5))
print(f"Os números gerados foram: {numeros}")
print(f"O maior número gerado foi: {max(numeros)}")
print(f"O menor número gerado foi: {min(numeros)}")