'''Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios. Guarde esses resultados em um dicionário em Python.
 No final, coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.'''

from operator import itemgetter
from random import randint
from time import sleep

jogo = {
    'jogador_1': randint(1, 6),
    'jogador_2': randint(1, 6),
    'jogador_3': randint(1, 6),
    'jogador_4': randint(1, 6),
}

print('Valores sorteados: ')
for jogador, valor in jogo.items():
    print(f' {jogador} tirou {valor} no dado.')
    sleep(0.5)

ranking = sorted(jogo.items(), key=itemgetter(1), reverse=True)

print('Ranking dos jogadores: ')
for posicao, (jogador, valor) in enumerate(ranking, start= 1):
    print(f' {posicao}º lugar: {jogador} com {valor}')