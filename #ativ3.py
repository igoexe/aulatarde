#ativ3

# Recebe a senha
senha = input("Digite uma senha: ")
caracteres = len(senha)

# Verifica se tem apenas números
if senha.isdigit():
    print("⚠️ Sua senha contém apenas números, o que a torna pouco segura!")
    print("Sugestão: misture letras, números e símbolos.")
else:
    # Verifica o tamanho da senha
    if len(senha) < 9:
        print("🔴 Senha curta")
        print("Sugestão: use pelo menos 9 caracteres.")
    elif 9 <= len(senha) <= 11:
        print("🟡 Senha média.")
        print("Sugestão: aumente o tamanho e inclua símbolos (!, @, #...).")
    else:
        print("🟢 Senha boa")
        print("Dica: você já está usando uma boa senha.")

