#ativ 2

# Pergunta ao usuário
nome = input("Digite seu nome: ")
humor = input("Como você está se sentindo hoje? (feliz, animado, cansado, cheio de energia, estressado,): ").lower()

# Verificando o humor e respondendo
if humor == "feliz" or humor == "animado":
    print(f"{nome}, que ótimo! Que tal aproveitar para sair com amigos ou fazer algo produtivo que você gosta?")
elif humor == "cansado":
    print(f"{nome}, parece que você precisa descansar. Que tal tirar um cochilo ou relaxar um pouco?")
elif humor == "estressado":
    print(f"{nome}, talvez seja uma boa ideia fazer algo relaxante, como ouvir música ou dar uma caminhada.")
elif humor == "cheio de energia":
    print(f"{nome}, que ótimo! Que tal aproveitar essa energia para praticar um esporte ou fazer uma atividade física?")
else:
    print(f"{nome}, não entendi muito bem, mas que tal fazer uma pausa e cuidar de você um pouco?")