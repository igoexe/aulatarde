#or2

nota = float(input("Digite a nota final do aluno: "))
frequencia = float(input("Digite a frequência do aluno (%): "))

if nota >= 7 or frequencia >= 75:
    print("Aluno aprovado.")
else:
    print("Aluno reprovado.")