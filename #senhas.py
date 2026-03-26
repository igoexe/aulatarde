#senhas 

senha = input("Crie uma senha: ")

confirmacao = ""

while senha != confirmacao:
    confirmacao = input("Digite a senha novamente: ")
    
    if senha != confirmacao:
        print("Erro: as senhas não coincidem. Tente novamente.")

print("Senha confirmada com sucesso!")
