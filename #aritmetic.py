#aritmetic

quantidade = int(input("Quantas notas você deseja informar? "))

soma = 0

for i in range(quantidade):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    soma += nota

media = soma / quantidade

print(f"Média aritmética: {media:.2f}")