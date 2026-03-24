#and4

salario = float(input("Digite o salário do funcionário: "))
tempo_empresa = int(input("Digite o tempo de empresa (em anos): "))

if salario < 3000 and tempo_empresa >= 2:
    print("Bônus concedido.")
else:
    print("Bônus não concedido.")