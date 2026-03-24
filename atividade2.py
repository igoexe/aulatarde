#atividade2.py

# idade do usuário
idade = int(input("Digite a sua idade: "))

# Verifica a idade
if idade >= 18:
    print("Você é adulto.")
elif idade >= 12:
    print("Você é adolescente.")
else:
    print("Você é uma criança.")