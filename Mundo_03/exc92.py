'''Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-o (com idade) em um dicionário.
Se por acaso a CTPS for diferente de ZERO, o dicionário receberá também o ano de contratação e o salário.
Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar. '''

nome = str(input('Nome: '))
nascimento = int(input('Ano de nascimento: '))
idade = 2026 - nascimento
ctps = int(input('Carteira de trabalho (0 não tem): '))


dados = {
    'nome': nome,
    'idade': idade,
    'ctps': ctps,
}


if ctps != 0:
    ano_contratacao = int(input('Ano de contratação: '))
    salario = float(input('Salário: '))

    dados['contratacao'] = ano_contratacao
    dados['salario'] = salario

    aposentadoria = (ano_contratacao + 35)
    dados['aposentadoria'] = aposentadoria

    print('Dados do trabalhador:')
    for key, valor in dados.items():
        print(f'- {key}: {valor}')