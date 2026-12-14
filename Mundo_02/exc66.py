# Crie um programa que leia números inteiros pelo teclado. 
# O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada. 
# No final, mostre quantos números foram digitados e qual foi a soma entre elas (desconsiderando o flag 999).


soma = cont = 0

while True:
    num = int(input('Digite um número inteiro (999 para pararar): '))
    if num == 999:
        break
    cont += 1
    soma += num
    print(f'Você digitou {num} e a soma atual é {soma}.')
print(f'Você digitou {cont} números e a soma entre eles é {soma}.')
