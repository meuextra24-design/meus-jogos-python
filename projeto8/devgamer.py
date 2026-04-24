import pygame
import random
import sys

# Configuração da tela
pygame.init()
largura, altura = 800, 800
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Meu Jogo com Pixel Art")

relogio = pygame.time.Clock()

# Cores
branco = (255, 255, 255)
verde = (0, 200, 0)
vermelho = (255, 0, 0)

# --- CARREGAMENTO DE IMAGENS ---
# Aqui carregamos a imagem UMA VEZ antes do jogo começar
try:
    # Ajustei para o nome exato que você me passou
    img_player = pygame.image.load("imagens python\personagem png.jpg").convert_alpha()
    # Redimensionamos a imagem para 40x40 pixels (um pouco maior que o Rect para destacar)
    img_player = pygame.transform.scale(img_player, (40, 40))
except:
    print("ERRO: O arquivo 'personagem png.jpg' não foi encontrado!")
    # Criamos uma superfície azul simples caso a imagem falhe, para o jogo não quebrar
    img_player = pygame.Surface((30, 30))
    img_player.fill((50, 150, 255))

# Jogador (o Rect continua existindo para a FÍSICA de colisão)
personagem = pygame.Rect(100, altura // 2, 30, 30)
gravidade_valor = 0
forca_pulo = -8

# Pilastras
pilastras = []
espaco_pilastra = 200
largura_pilastra = 70
velocidade_pilastra = 4

def nova_pilastra():
    altura_topo = random.randint(50, altura - espaco_pilastra - 50)
    topo = pygame.Rect(largura, 0, largura_pilastra, altura_topo)
    base = pygame.Rect(largura, altura_topo + espaco_pilastra, largura_pilastra, altura)
    return [topo, base, False]

# Pontos
pontos = 0
fonte = pygame.font.SysFont(None, 36)

def mostrar_pontos():
    texto = fonte.render(f"Pontos: {pontos}", True, (0, 0, 0))
    tela.blit(texto, (10, 10))

# Inicialização
pilastras.append(nova_pilastra())
rodando = True

# --- LOOP PRINCIPAL ---
while rodando:
    relogio.tick(60)
    tela.fill(branco)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                gravidade_valor = forca_pulo

    # Lógica do Jogador
    gravidade_valor += 0.5
    personagem.y += int(gravidade_valor)

    # Lógica das Pilastras
    if pilastras[-1][0].x < largura - 350:
        pilastras.append(nova_pilastra())

    novas_pilastras = []
    for p in pilastras:
        topo, base, marcado = p
        topo.x -= velocidade_pilastra
        base.x -= velocidade_pilastra

        # Desenha as pilastras
        pygame.draw.rect(tela, verde, topo)
        pygame.draw.rect(tela, verde, base)

        # Checa Colisão
        if personagem.colliderect(topo) or personagem.colliderect(base):
            rodando = False

        # Checa Pontos
        if topo.right < personagem.left and not marcado:
            pontos += 1
            p[2] = True

        if topo.right > 0:
            novas_pilastras.append(p)
    
    pilastras = novas_pilastras

    # Morte por queda ou teto
    if personagem.top <= 0 or personagem.bottom >= altura:
        rodando = False

    # --- DESENHO DO PERSONAGEM (IMAGEM) ---
    # Usamos o Rect (personagem.x, personagem.y) para saber ONDE desenhar a imagem
    tela.blit(img_player, (personagem.x - 5, personagem.y - 5))

    mostrar_pontos()
    pygame.display.flip()

# --- FIM DE JOGO ---
tela.fill(vermelho)
texto_fim = fonte.render(f"GAME OVER! Pontos: {pontos}", True, (255, 255, 255))
tela.blit(texto_fim, (largura // 2 - texto_fim.get_width() // 2, altura // 2))
pygame.display.flip()
pygame.time.delay(3000)
pygame.quit()
sys.exit()   