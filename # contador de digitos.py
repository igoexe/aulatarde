# contador de digitos

numero = int(input("Digite um número: "))

# Remove o sinal, caso seja negativo
numero = abs(numero)

contador = 0

# Caso especial para o número 0
if numero == 0:
    contador = 1
else:
    while numero > 0:
        numero = numero // 10  # remove o último dígito
        contador += 1

print("Quantidade de dígitos:", contador)