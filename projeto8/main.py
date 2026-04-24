import pygame
import random

# --- 1. Inicialização do Pygame ---
pygame.init()

# --- 2. Configurações da Tela ---
largura_tela = 800
altura_tela = 600
tela = pygame.display.set_mode((largura_tela, altura_tela))
pygame.display.set_caption("Jogo da Forca - Pygame")

# --- Cores ---
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (255, 0, 0)

# --- Fontes ---
# Escolha uma fonte e um tamanho para a palavra, mensagens, etc.
fonte_palavra = pygame.font.Font(None, 74) # None usa a fonte padrão do Pygame
fonte_pequena = pygame.font.Font(None, 36)

# --- Variáveis do Jogo da Forca ---
palavras = ["mar", "papagaio", "planeta", "computador", "programacao"]
palavra_secreta = random.choice(palavras).lower()
letras_descobertas = ["_" for _ in palavra_secreta]
letras_tentadas = []
tentativas_restantes = 6
status_jogo = "jogando" # pode ser "jogando", "ganhou", "perdeu"

# --- Funções de Desenho ---
def desenhar_forca(tentativas):
    # Aqui você desenharia as linhas da forca e do boneco
    # dependendo do número de tentativas restantes.
    # Para simplificar, vou apenas desenhar o chão.
    pygame.draw.line(tela, PRETO, (100, 500), (300, 500), 5) # Chão

    # Você precisará adicionar mais linhas e círculos para o boneco.
    # Ex:
    if tentativas < 6: # cabeça
        pygame.draw.circle(tela, PRETO, (200, 200), 30, 3)
    if tentativas < 5: # corpo
        pygame.draw.line(tela, PRETO, (200, 230), (200, 350), 3)
    if tentativas < 4: # braço esquerdo
        pygame.draw.line(tela, PRETO, (200, 250), (150, 300), 3)
    if tentativas < 3: # braço direito
        pygame.draw.line(tela, PRETO, (200, 250), (250, 300), 3)
    if tentativas < 2: # perna esquerda
        pygame.draw.line(tela, PRETO, (200, 350), (170, 420), 3)
    if tentativas < 1: # perna direita
        pygame.draw.line(tela, PRETO, (200, 350), (230, 420), 3)


def desenhar_tela():
    tela.fill(BRANCO) # Preenche o fundo com branco

    # Desenha a forca
    desenhar_forca(tentativas_restantes)

    # Desenha a palavra secreta (com underscores e letras reveladas)
    texto_palavra = fonte_palavra.render(" ".join(letras_descobertas), True, PRETO)
    tela.blit(texto_palavra, (largura_tela // 2 - texto_palavra.get_width() // 2, 100))

    # Desenha as letras já tentadas
    texto_letras_tentadas = fonte_pequena.render(f"Tentadas: {', '.join(sorted(letras_tentadas))}", True, PRETO)
    tela.blit(texto_letras_tentadas, (50, altura_tela - 50))

    # Desenha as tentativas restantes
    texto_tentativas = fonte_pequena.render(f"Tentativas: {tentativas_restantes}", True, PRETO)
    tela.blit(texto_tentativas, (largura_tela - texto_tentativas.get_width() - 50, altura_tela - 50))

    # Desenha mensagens de status
    if status_jogo == "ganhou":
        mensagem = fonte_palavra.render("VOCÊ GANHOU!", True, VERMELHO)
        tela.blit(mensagem, (largura_tela // 2 - mensagem.get_width() // 2, altura_tela // 2))
    elif status_jogo == "perdeu":
        mensagem = fonte_palavra.render(f"VOCÊ PERDEU! A palavra era: {palavra_secreta.upper()}", True, VERMELHO)
        tela.blit(mensagem, (largura_tela // 2 - mensagem.get_width() // 2, altura_tela // 2))

    pygame.display.flip() # Atualiza a tela

# --- Loop Principal do Jogo ---
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        elif evento.type == pygame.KEYDOWN and status_jogo == "jogando":
            # Captura a tecla pressionada
            if evento.unicode.isalpha() and len(evento.unicode) == 1:
                chute = evento.unicode.lower()

                if chute in letras_tentadas:
                    print(f"Você já tentou a letra '{chute}'.") # Apenas para debug, exibir no Pygame seria melhor
                else:
                    letras_tentadas.append(chute)

                    if chute in palavra_secreta:
                        for i, letra in enumerate(palavra_secreta):
                            if letra == chute:
                                letras_descobertas[i] = chute
                    else:
                        tentativas_restantes -= 1

    # Atualiza o status do jogo
    if "_" not in letras_descobertas and status_jogo == "jogando":
        status_jogo = "ganhou"
    elif tentativas_restantes <= 0 and status_jogo == "jogando":
        status_jogo = "perdeu"

    desenhar_tela() # Desenha tudo na tela

# --- Finalização do Pygame ---
pygame.quit()
