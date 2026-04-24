import pygame
import sys

pygame.init()

# --- Configurações da Tela ---
TAMANHO_TELA = (800, 800)
TELA = pygame.display.set_mode(TAMANHO_TELA)
pygame.display.set_caption("Breakout Melhorado")

# --- Cores ---
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
AMARELO = (255, 255, 0)

# --- Fontes ---
FONTE_GRANDE = pygame.font.Font(None, 74) # Para Game Over
FONTE_MEDIA = pygame.font.Font(None, 50) # Para pontuação e vidas
FONTE_PEQUENA = pygame.font.Font(None, 30) # Para instruções

# --- Barra (Jogador) ---
LARGURA_BARRA = 100
ALTURA_BARRA = 15
barra = pygame.Rect(TAMANHO_TELA[0] // 2 - LARGURA_BARRA // 2, 750, LARGURA_BARRA, ALTURA_BARRA)
VELOCIDADE_BARRA = 8

# --- Bola ---
TAMANHO_BOLA = 15
bola = pygame.Rect(TAMANHO_TELA[0] // 2 - TAMANHO_BOLA // 2, TAMANHO_TELA[1] // 2 - TAMANHO_BOLA // 2, TAMANHO_BOLA, TAMANHO_BOLA)
velocidade_bola = [5, -5] # Velocidade inicial da bola

# --- Blocos ---
BLOCO_LARGURA = 70
BLOCO_ALTURA = 25
BLOCO_ESPACO = 10
blocos = []

def criar_blocos():
    novos_blocos = []
    # Calculando o início para centralizar os blocos
    total_largura_blocos = 9 * (BLOCO_LARGURA + BLOCO_ESPACO) - BLOCO_ESPACO
    inicio_x = (TAMANHO_TELA[0] - total_largura_blocos) // 2

    for linha in range(4): # 4 linhas de blocos
        for coluna in range(9): # 9 blocos por linha
            x = inicio_x + coluna * (BLOCO_LARGURA + BLOCO_ESPACO)
            y = 50 + linha * (BLOCO_ALTURA + BLOCO_ESPACO) # Começa 50 pixels abaixo do topo
            bloco = pygame.Rect(x, y, BLOCO_LARGURA, BLOCO_ALTURA)
            novos_blocos.append(bloco)
    return novos_blocos

# --- Variáveis do Jogo ---
pontuacao = 0
vidas = 3
estado_jogo = "MENU" # Pode ser "MENU", "JOGANDO", "GAME_OVER"

# --- Funções do Jogo ---
def resetar_jogo():
    global pontuacao, vidas, bola, barra, blocos, velocidade_bola, estado_jogo
    pontuacao = 0
    vidas = 3
    bola = pygame.Rect(TAMANHO_TELA[0] // 2 - TAMANHO_BOLA // 2, TAMANHO_TELA[1] // 2 - TAMANHO_BOLA // 2, TAMANHO_BOLA, TAMANHO_BOLA)
    barra = pygame.Rect(TAMANHO_TELA[0] // 2 - LARGURA_BARRA // 2, 750, LARGURA_BARRA, ALTURA_BARRA)
    velocidade_bola = [5, -5]
    blocos = criar_blocos()
    estado_jogo = "JOGANDO"

def mostrar_menu():
    TELA.fill(PRETO)
    titulo = FONTE_GRANDE.render("BREAKOUT", True, BRANCO)
    instrucoes = FONTE_MEDIA.render("Pressione ESPAÇO para Começar", True, BRANCO)
    TELA.blit(titulo, (TAMANHO_TELA[0] // 2 - titulo.get_width() // 2, TAMANHO_TELA[1] // 2 - 100))
    TELA.blit(instrucoes, (TAMANHO_TELA[0] // 2 - instrucoes.get_width() // 2, TAMANHO_TELA[1] // 2 + 50))
    pygame.display.update()

def mostrar_game_over():
    TELA.fill(PRETO)
    game_over_texto = FONTE_GRANDE.render("GAME OVER", True, VERMELHO)
    pontuacao_final_texto = FONTE_MEDIA.render(f"Pontuação Final: {pontuacao}", True, BRANCO)
    instrucoes = FONTE_PEQUENA.render("Pressione R para Reiniciar ou Q para Sair", True, BRANCO)

    TELA.blit(game_over_texto, (TAMANHO_TELA[0] // 2 - game_over_texto.get_width() // 2, TAMANHO_TELA[1] // 2 - 100))
    TELA.blit(pontuacao_final_texto, (TAMANHO_TELA[0] // 2 - pontuacao_final_texto.get_width() // 2, TAMANHO_TELA[1] // 2))
    TELA.blit(instrucoes, (TAMANHO_TELA[0] // 2 - instrucoes.get_width() // 2, TAMANHO_TELA[1] // 2 + 80))
    pygame.display.update()

# --- Criação inicial dos blocos ---
blocos = criar_blocos()

# --- Loop Principal ---
clock = pygame.time.Clock()
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if estado_jogo == "MENU" and evento.key == pygame.K_SPACE:
                resetar_jogo()
            elif estado_jogo == "GAME_OVER":
                if evento.key == pygame.K_r:
                    resetar_jogo()
                elif evento.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

    if estado_jogo == "MENU":
        mostrar_menu()
        continue # Pula o resto do loop enquanto estiver no menu

    if estado_jogo == "GAME_OVER":
        mostrar_game_over()
        continue # Pula o resto do loop enquanto estiver na tela de game over

    # --- Lógica do Jogo (Apenas no estado JOGANDO) ---
    TELA.fill(PRETO)

    # Movimento da barra
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and barra.left > 0:
        barra.x -= VELOCIDADE_BARRA
    if teclas[pygame.K_RIGHT] and barra.right < TAMANHO_TELA[0]:
        barra.x += VELOCIDADE_BARRA

    # Movimento da bola
    bola.x += velocidade_bola[0]
    bola.y += velocidade_bola[1]

    # Colisão com paredes
    if bola.left <= 0 or bola.right >= TAMANHO_TELA[0]:
        velocidade_bola[0] *= -1 # Inverte a direção X
    if bola.top <= 0:
        velocidade_bola[1] *= -1 # Inverte a direção Y

    # Colisão com a barra
    if bola.colliderect(barra):
        # Garante que a bola não fique "presa" na barra
        if velocidade_bola[1] > 0: # Apenas inverte se a bola estiver vindo de cima para baixo
            velocidade_bola[1] *= -1

            # Ajusta a direção horizontal baseada no local de impacto na barra
            # Determina o ponto de impacto relativo na barra (-1.0 para a esquerda, 1.0 para a direita)
            impacto_relativo = (bola.centerx - barra.centerx) / (LARGURA_BARRA / 2)
            # Aumenta o componente horizontal da velocidade para criar um "ricochete"
            velocidade_bola[0] = impacto_relativo * abs(velocidade_bola[1]) # Usa o abs para garantir que sempre haja um componente Y

    # Colisão com blocos
    for bloco in blocos[:]: # Itera sobre uma cópia da lista
        if bola.colliderect(bloco):
            blocos.remove(bloco)
            pontuacao += 10 # Aumenta a pontuação
            velocidade_bola[1] *= -1 # Inverte a direção Y da bola
            break # Importante: sai do loop após atingir o primeiro bloco

    # Verificar se todos os blocos foram destruídos (próximo nível/vitória)
    if not blocos:
        # Por simplicidade, vamos reiniciar com mais vidas e uma mensagem de vitória
        print("Parabéns! Você limpou a tela!")
        vidas += 1 # Ganha uma vida extra
        blocos = criar_blocos() # Cria um novo conjunto de blocos
        bola.center = (TAMANHO_TELA[0] // 2, TAMANHO_TELA[1] // 2) # Reseta a posição da bola
        velocidade_bola = [abs(velocidade_bola[0]) * -1, abs(velocidade_bola[1]) * -1] # Reinicia a velocidade
        pygame.time.wait(1000) # Pausa por 1 segundo

    # Perda de vida / Game Over
    if bola.bottom >= TAMANHO_TELA[1]:
        vidas -= 1
        if vidas <= 0:
            estado_jogo = "GAME_OVER"
        else:
            # Reseta a posição da bola e da barra após perder uma vida
            bola.center = (TAMANHO_TELA[0] // 2, TAMANHO_TELA[1] // 2)
            barra.centerx = TAMANHO_TELA[0] // 2
            velocidade_bola = [5, -5] # Reinicia a velocidade da bola para cima

    # --- Desenhar Objetos ---
    pygame.draw.rect(TELA, AZUL, barra)
    pygame.draw.ellipse(TELA, BRANCO, bola)

    for bloco in blocos:
        pygame.draw.rect(TELA, VERMELHO, bloco) # Você pode variar as cores aqui!

    # Desenhar Pontuação e Vidas
    texto_pontuacao = FONTE_MEDIA.render(f"Pontos: {pontuacao}", True, AMARELO)
    texto_vidas = FONTE_MEDIA.render(f"Vidas: {vidas}", True, VERDE)
    TELA.blit(texto_pontuacao, (10, 10))
    TELA.blit(texto_vidas, (TAMANHO_TELA[0] - texto_vidas.get_width() - 10, 10))

    pygame.display.update()
    clock.tick(60) # Limita a 60 FPS