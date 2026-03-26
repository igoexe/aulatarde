#media alunos

turmas = int(input("Informe a quantidade de turmas: "))

total_alunos = 0

for i in range(turmas):
    while True:
        alunos = int(input(f"Informe a quantidade de alunos da turma {i+1}: "))
        
        if 0 < alunos <= 40:
            total_alunos += alunos
            break
        else:
            print("Erro: o número de alunos deve ser entre 1 e 40.")

media = total_alunos / turmas

print(f"Média de alunos por turma: {media:.2f}")