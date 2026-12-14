''' Crie um programa que gerencie o aproveitamento de um jogador de futebol. 
O programa vai ler o nome do jogador e quantas partidas ele jogou.
Depois vai ler a quantidade de gols feitos em cada partida. 
No final, tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato.'''


nome = str(input('Nome do jogador: '))
partidas = int(input(f'Quantas partidas {nome} jogou? '))

gols = []
for c in range(partidas):
    gols.append(int(input(f'Quantos gols na partida {c + 1}? ')))

total_gols = sum(gols)

jogador = {
    'nome': nome,
    'partidas': partidas,
    'gols': gols,
    'total': total_gols
}

print('*** Dados do jogador ***')
for k, v in jogador.items():
    print(f' - {k}: {v}')
    