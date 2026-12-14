# Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. 
# No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

valores = []
for i in range(5):
    valor = int(input(f'Digite o {i+1}º valor:'))
    valores.append(valor)

print(f'Valores digitados: {valores}')
print(f'Maior valor: {max(valores)} na posição {valores.index(max(valores))}')
print(f'Menor valor: {min(valores)} na posição {valores.index(min(valores))}')