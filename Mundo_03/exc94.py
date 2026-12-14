'''Crie um programa que leia nome, sexo e idade de várias pessoas, guardando os dados de cada pessoa em um dicionário e todos os dicionários em uma lista.
No final, mostre: 
A) Quantas pessoas foram cadastradas 
B) A média de idade 
C) Uma lista com as mulheres 
D) Uma lista de pessoas com idade acima da média '''


galera = []
soma_idades = 0

while True:
    pessoa = {}
    pessoa["nome"] = input("Nome: ").strip()

    while True:
        sexo = input("Sexo [M/F]: ").strip().upper()
        if sexo in ("M", "F"):
            pessoa["sexo"] = sexo
            break
        print("Erro! Digite apenas M ou F.")

    pessoa["idade"] = int(input("Idade: "))
    soma_idades += pessoa["idade"]
    galera.append(pessoa)

    while True:
        continuar = input("Quer continuar? [S/N] ").strip().upper()
        if continuar in ("S", "N"):
            break
        print("Erro! Digite apenas S ou N.")

    if continuar == "N":
        break

total_pessoas = len(galera)
media_idade = soma_idades / total_pessoas if total_pessoas > 0 else 0

print("-" * 40)
print(f"A) Ao todo temos {total_pessoas} pessoa(s) cadastrada(s).")
print(f"B) A média de idade é de {media_idade:.2f} anos.")

print("C) As mulheres cadastradas foram: ", end="")
mulheres = [p["nome"] for p in galera if p["sexo"] == "F"]
if mulheres:
    print(", ".join(mulheres))
else:
    print("nenhuma.")

print("D) Lista das pessoas que estão acima da média de idade:")
acima_da_media = [p for p in galera if p["idade"] > media_idade]
if acima_da_media:
    for p in acima_da_media:
        print(f"   - nome = {p['nome']}; sexo = {p['sexo']}; idade = {p['idade']}")
else:
    print("   Nenhuma pessoa acima da média.")