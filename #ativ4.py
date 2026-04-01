#ativ4

# Entrada de dados
energia = int(input("Digite o nível de bateria (0 a 100): "))
item = input("Você possui um powerbank? (sim ou não): ").lower()

# Validação dos dados
if energia < 0 or energia > 100 or (item != "sim" and item != "não" and item != "nao"):
    print("❌ Valores inválidos! Verifique os dados informados.")
else:
    # Regras de acesso
    if energia < 30:
        print("🚫 Acesso negado! Sua bateria está muito baixa para entrar no abrigo.")
    
    elif 30 <= energia <= 70:
        if item == "sim":
            print("✅ Acesso permitido! Sua bateria é suficiente e você possui o powerbank.")
        else:
            print("🚫 Acesso negado! Você precisa de um powerbank para entrar com esse nível de bateria.")
    
    else:  # energia > 70
        print("✅ Acesso permitido! Sua bateria está alta, entrada liberada automaticamente.")