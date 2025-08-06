# tabuleiro do jogo

GAME = True

def mostra_tabuleiro(tab):
    for linha in tab:
        print(" | ".join(linha))

def verifica_vitoria(tab, jogador):
    # verificar linhs
    for i in range(3):
        if tab[i][0] == jogador and tab[i][1] == jogador and tab[i][2] == jogador:
            return True

    # verificar colunas
    for i in range(3):
        if tab[0][i] == jogador and tab[1][i] == jogador and tab[2][i] == jogador:
            return True

    # verifica diagonal 1
    if tab[0][0] == jogador and tab[1][1] == jogador and tab[2][2] == jogador:
            return True
    

    # verifica diagonal 2
    if tab[0][2] == jogador and tab[1][1] == jogador and tab[2][0] == jogador:
            return True

    return False

tabuleiro = [['1','2','3'],['4','5','6'],['7','8','9']]
jogador_atual = 'X'

while GAME:

    mostra_tabuleiro(tabuleiro)
    escolha = input(f"Jogador {jogador_atual} escolha uma posição de 1 a 9: ")
    posicao = int(escolha) -1
    linha, coluna = posicao//3, posicao % 3

    if tabuleiro[linha][coluna] in ['X', 'O']:
        print('Posicao ja ocupada, escolha outra!')
        continue

    tabuleiro[linha][coluna] = jogador_atual

    if verifica_vitoria(tabuleiro, jogador_atual):
         mostra_tabuleiro(tabuleiro)
         print(f"Jogador {jogador_atual} VENCEU!!!")
         break

    if jogador_atual == 'O':
        jogador_atual = 'X'
    else:
        jogador_atual = 'O'
