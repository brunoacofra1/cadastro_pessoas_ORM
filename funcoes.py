def escolha_usuario(escolha):
    try:
        escolha = int(escolha)
        if  not 1 <= escolha < 4:
            print("Voce digirou um numero fora da escala do menu")
            input("Pressione Enter...")
        return escolha
    except ValueError as e:
        print("Erro voce noa digitou um numero!!!!!")
        input("Pressione Enter...")
        return None