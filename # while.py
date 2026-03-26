# while

while True:
    try:
        nota = float(input("Digite uma nota entre 0 e 10: "))
        
        if 0 <= nota <= 10:
            print("Nota válida:", nota)
            break
        else:
            print("Erro: a nota deve estar entre 0 e 10.")
    
    except ValueError:
        print("Erro: por favor, digite um número válido.")