'''Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:

a) Os 5 primeiros times.

b) Os últimos 4 colocados.

c) Times em ordem alfabética.

d) Em que posição está o time da Chapecoense'''

# FEITO COM BASE NA TABELA DO CAMPEONATO BRASILEIRO DE 2026 ATÉ A 35º RODADA, A TABELA ESTÁ DA SEGUINTE FORMA:

tabela = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Athletico', 'Bahia', 'Atlético-MG', 'Santos', 'Bragantino', 
          'Vasco', 'São Paulo', 'Botafogo', 'Coritiba', 'Vitória', 'Mirassol', 'Corinthians', 'Internacional', 'Grêmio', 'Remo', 'Chapecoense')

primeiros_cinco = tabela[:5]
ultimos_quatro = tabela[-4:]
ordem_alfabetica = sorted(tabela)
chap = tabela.index('Chapecoense') + 1


def formatar_lista(itens):
    itens = list(itens)
    if len(itens) == 0:
        return ''
    if len(itens) == 1:
        return itens[0]
    return f"{', '.join(itens[:-1])} e {itens[-1]}"


print(f'Os 5 primeiros times são: {formatar_lista(primeiros_cinco)}.')
print(f'Estão na zona de rebaixamento (últimos 4 colocados): {formatar_lista(ultimos_quatro)}.')
print(f'Times em ordem alfabética: {formatar_lista(ordem_alfabetica)}.')
print(f'O time da Chapecoense está na {chap}º posição da tabela.')

