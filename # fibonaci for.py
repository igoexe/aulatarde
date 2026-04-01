# fibonaci for

# Solicita quantos termos o usuário quer ver
n = int(input("Quantos termos da sequência de Fibonacci você quer? "))

# Inicializa os valores
a = 0
b = 1

# Loop for que se repete 'n' vezes
for i in range(100):
    if a > n:
        break
    print(a)  # Mostra o valor atual

    # Atualiza os valores da sequência
    a, b = b, a + b