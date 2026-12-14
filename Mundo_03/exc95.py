# Aprimore o desafio 93 para que ele funcione com vários jogadores, incluindo um sistema de visualização de detalhes do aproveitamento de cada jogador.


# Aprimore o desafio 93 para que ele funcione com vários jogadores, incluindo um sistema de visualização de detalhes do aproveitamento de cada jogador.

equipa = []

while True:
    jogador = {}
    jogador['nome'] = str(input('Nome do jogador: ')).strip()
    partidas = int(input(f"Quantas partidas {jogador['nome']} jogou? "))

    golos = []
    for c in range(partidas):
        golos.append(int(input(f'Quantos golos na partida {c + 1}? ')))

    jogador['partidas'] = partidas
    jogador['golos'] = golos
    jogador['total'] = sum(golos)

    equipa.append(jogador.copy())

    while True:
        continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
        if continuar in ('S', 'N'):
            break
        print('ERRO! Responde apenas S ou N.')

    if continuar == 'N':
        break

print('-' * 50)
print(f"{'cod':<4} {'nome':<15} {'golos':<20} {'total':>6}")
print('-' * 50)
for indice, j in enumerate(equipa):
    print(f"{indice:<4} {j['nome']:<15} {str(j['golos']):<20} {j['total']:>6}")
print('-' * 50)

while True:
    busca = int(input('Mostrar dados de qual jogador? (999 para parar): '))
    if busca == 999:
        break
    if busca < 0 or busca >= len(equipa):
        print(f'ERRO! Não existe jogador com o código {busca}.')
    else:
        jogador_selecionado = equipa[busca]
        print(f" -- LEVANTAMENTO DO JOGADOR {jogador_selecionado['nome'].upper()}:")
        for partida_num, g in enumerate(jogador_selecionado['golos'], start=1):
            print(f'    No jogo {partida_num} fez {g} golos.')

print('<<< VOLTE SEMPRE >>>')