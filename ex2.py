def saude(nivel):
    if nivel >= 6:
        print(f"Você está com o nível de saúde {nivel}, parabéns!")
    else:
        print(f"Você não está com o nível ideal, {nivel}. Melhore sua saúde!")

print("Digite o número que você acha que está sua saúde:")
nivel = int(input())
saude(nivel)