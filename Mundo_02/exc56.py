# Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas.
#  No final do programa, mostre: a média de idade do grupo, qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.




soma_idade = 0
media_idade = 0
maior_idade_H = 0
nome_velho = ''
totmulher_20 = 0

for p in range(1, 5):
    print(f'-----{p}º PESSOA-----')
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo[M/F]: ')).strip()

    if p == 1 and sexo in 'Mm':
        maior_idade_H = idade
        nome_velho = nome
    if sexo in 'Mm' and idade > maior_idade_H:
        maior_idade_H = idade
        nome_velho = nome
    if sexo in 'Ff' and idade < 20:
        totmulher_20 += 1

    soma_idade += idade

media_idade = soma_idade / 4
print(f"A média da idade do grupo é de {media_idade} anos")
print(f'O homem mais velho tem {maior_idade_H} anos e se chama {nome_velho}')
print(f'Ao todo são {totmulher_20} mulheres com menos de 20 anos.')