# cadastros

# Passo 1: Perguntar quantas pessoas vão ser cadastradas
quantidade = int(input("Informe a quantidade de pessoas: "))

# Passo 2: Inicializar contadores
i = 0                  # Conta quantas pessoas já foram processadas
entraram = 0           # Conta quantas pessoas entraram
barradas = 0           # Conta quantas pessoas foram barradas
sem_convite = 0        # Conta quantas pessoas entraram sem convite

# Passo 3: Loop para processar cada pessoa usando while
while i < quantidade:
    # Passo 3a: Perguntar idade
    idade = int(input("Digite a idade da pessoa: "))

    # Passo 3b: Perguntar se possui convite
    convite = int(input("Possui convite? (1 = sim, 0 = não): "))

    # Passo 4: Aplicar regras de entrada
    if idade < 16:
        # Menores de 16 anos não entram
        print("Entrada negada.")
        barradas += 1

    elif 16 <= idade <= 17:
        # Pessoas de 16 ou 17 anos só entram com convite
        if convite == 1:
            print("Entrada permitida.")
            entraram += 1
        else:
            print("Entrada negada (menor sem convite).")
            barradas += 1

    else:  # idade >= 18
        # Maiores de 18 anos entram sempre
        print("Entrada permitida.")
        entraram += 1
        if convite == 0:
            sem_convite += 1

    # Passo 5: Incrementar o contador para ir para a próxima pessoa
    i += 1

# Passo 6: Exibir o resultado final
print("\nResumo do evento:")
print("Pessoas que entraram:", entraram)
print("Pessoas que foram barradas:", barradas)
print("Pessoas que entraram sem convite:", sem_convite)