#or1

idade = int(input("Digite sua idade: "))
autorizacao = input("Você possui autorização dos responsáveis? (sim/não): ").lower()

if idade >= 18 or autorizacao == "sim":
    print("Entrada permitida no evento.")
else:
    print("Entrada não permitida.")