'''Faça um programa que tenha uma função notas() que pode receber várias notas de alunos e vai retornar um dicionário com as seguintes informações:
 - Quantidade de notas
    - A maior nota
    - A menor nota
    - A média da turma
    - A situação (opcional)'''




def notas(*num, sit=False):
    """Analisa notas e situações de vários alunos.

    :param num: uma ou mais notas dos alunos (aceita várias).
    :param sit: valor opcional, indicando se deve ou não adicionar a situação.
    :return: dicionário com várias informações sobre a situação da turma.
    """
    boletim = {}
    boletim["total"] = len(num)

    if boletim["total"] > 0:
        boletim["maior"] = max(num)
        boletim["menor"] = min(num)
        boletim["media"] = round(sum(num) / boletim["total"], 2)

        if sit:
            if boletim["media"] >= 7:
                boletim["situacao"] = "BOA"
            elif boletim["media"] >= 5:
                boletim["situacao"] = "RAZOÁVEL"
            else:
                boletim["situacao"] = "RUIM"
    else:
        boletim["maior"] = None
        boletim["menor"] = None
        boletim["media"] = 0
        if sit:
            boletim["situacao"] = "SEM NOTAS"

    return boletim


# Programa principal
resp = notas(5.5, 2.5, 1.5, 8.5, sit=True)
print(resp)
