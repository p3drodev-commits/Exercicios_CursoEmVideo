# Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário. No final, mostre o conteúdo da estrutura na tela.

nome = str(input('Nome do aluno: '))
media = float(input(f'Média do aluno: '))

if media >= 7:
    situacao = 'Aprovado'
elif media >= 5:
    situacao = 'Recuperação'
else:
    situacao = 'Reprovado'

aluno = {
    'nome': nome,
    'media': media,
    'situacao': situacao,
}

print('Dados do aluno:')
for key, valor in aluno.items():
    print(f'- {key.capitalize()}: {valor}')