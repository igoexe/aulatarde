#ativ1

# 1. Entrada de dados
cidade = input("Digite o nome da sua cidade: ")
ano = int(input("Digite o ano atual: "))
temperatura = float(input("Digite a temperatura média da sua cidade: "))

# Exibindo frase
print(f"Na cidade de {cidade}, no ano de {ano}, a temperatura média é de {temperatura}°C.")

# 2. Operações matemáticas
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Calculando
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2

# Evitando erro na divisão por zero
if num2 != 0:
    divisao = num1 / num2
else:
    divisao = "Não é possível dividir por zero"

# Exibindo resultados
print("\nResultados:")
print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
print(f"Divisão: {divisao}")