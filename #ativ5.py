#ativ5

# Entrada de dados
tipo = input("Digite o tipo de combustível (alcool/gasolina): ").lower()
litros = float(input("Digite a quantidade de litros: "))

# Preços fixos (você pode alterar se quiser)
preco_alcool = 4.61
preco_gasolina = 6.53

# Verificando o tipo de combustível
if tipo == "alcool":
    total = litros * preco_alcool
    
    if litros <= 20:
        desconto = total * 0.03
    else:
        desconto = total * 0.05

    total_final = total - desconto
    print(f"Total a pagar: R$ {total_final:.2f}")

elif tipo == "gasolina":
    total = litros * preco_gasolina
    
    if litros <= 20:
        desconto = total * 0.04
    else:
        desconto = total * 0.06

    total_final = total - desconto
    print(f"Total a pagar: R$ {total_final:.2f}")

else:
    print("Tipo de combustível inválido!")