#aula


contagem = int(input("digite ate que numero contar: "))


anterior = 0

proximo = 0


print("SEQUENCIA FIBONACCI")

def fibonacci():

for i in range(contagem+1):
     print(anterior)
     proximo = anterior+(1)
     anterior = atual
     atual = proximo