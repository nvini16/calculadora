numero = float(input("Digite um número e veja na tabuada:"))

for fator in range(1, 11):
    print(f"{numero} X {fator} = {numero*fator}".replace(".0", ""))