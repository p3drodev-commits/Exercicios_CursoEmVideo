'''Faça um mini-sistema que utilize o Interactive Help do Python.
O usuário vai digitar o comando e o manual vai aparecer. 
Quando o usuário digitar a palavra ‘FIM’, o programa se encerrará. Importante: use cores.'''


from time import sleep

# Códigos de cores ANSI (lembre-se de usar barra invertida \)
CORES = (
    "\033[m",          # 0 - sem cor
    "\033[0;30;41m",   # 1 - vermelho
    "\033[0;30;42m",   # 2 - verde
    "\033[0;30;43m",   # 3 - amarelo
    "\033[0;30;44m",   # 4 - azul
    "\033[0;30;45m",   # 5 - roxo
    "\033[7;30m",      # 6 - branco (invertido)
)


def ajuda(comando):
    titulo(f"Acessando o manual do comando '{comando}'", cor=4)
    print(CORES[6], end="")
    help(comando)
    print(CORES[0], end="")
    sleep(1)


def titulo(msg, cor=0):
    tamanho = len(msg) + 4
    print(CORES[cor], end="")
    print("~" * tamanho)
    print(f"  {msg}")
    print("~" * tamanho)
    print(CORES[0], end="")
    sleep(0.5)


# Programa principal
while True:
    titulo("SISTEMA DE AJUDA PyHELP", cor=2)
    comando = input("Função ou Biblioteca > ").strip()

    if comando.upper() == "FIM":
        break
    if comando:
        ajuda(comando)
    else:
        print(f"{CORES[3]}Digite o nome de uma função, método ou biblioteca (ou FIM para sair).{CORES[0]}")

titulo("ATÉ LOGO!", cor=1)
