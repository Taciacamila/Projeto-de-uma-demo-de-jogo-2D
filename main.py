import pygame
import sys
import os

# Inicializa pygame
pygame.init()

# Tamanho da tela
LARGURA, ALTURA = 800, 600
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Plataforma Completa")

# Cores
BRANCO = (255, 255, 255)
VERDE = (0, 200, 0)
PRETO = (0, 0, 0)
VERMELHO = (200, 0, 0)
VERDE_ESCURO = (0, 150, 0)

# Relógio
clock = pygame.time.Clock()

# Fontes
fonte = pygame.font.SysFont(None, 40)
fonte_menu = pygame.font.SysFont(None, 50)

# Caminho dos assets
if hasattr(sys, '_MEIPASS'):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CAMINHO_ASSETS = os.path.join(BASE_DIR, "assets")

# Carregar imagens
jogador_img = pygame.transform.scale(pygame.image.load(os.path.join(CAMINHO_ASSETS, "jogador.png")), (50, 50))
moeda_img = pygame.transform.scale(pygame.image.load(os.path.join(CAMINHO_ASSETS, "moeda.png")), (30, 30))
inimigo_img = pygame.transform.scale(pygame.image.load(os.path.join(CAMINHO_ASSETS, "inimigo.png")), (50, 50))

# Fundo
try:
    fundo = pygame.transform.scale(pygame.image.load(os.path.join(CAMINHO_ASSETS, "fundo.png")), (LARGURA, ALTURA))
except:
    fundo = None

# Sons
pygame.mixer.music.load(os.path.join(CAMINHO_ASSETS, "fundo.mp3"))
pygame.mixer.music.play(-1)
som_coleta = pygame.mixer.Sound(os.path.join(CAMINHO_ASSETS, "coleta.ogg"))
som_gameover = pygame.mixer.Sound(os.path.join(CAMINHO_ASSETS, "gameover.ogg"))

# Função do menu
def menu():
    opcoes = ["Iniciar", "Score", "Sair"]
    selecionado = 0

    while True:
        if fundo:
            TELA.blit(fundo, (0, 0))
        else:
            TELA.fill(BRANCO)
            
        titulo = fonte_menu.render("Menu Principal", True, PRETO)
        TELA.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 100))

        for i, opcao in enumerate(opcoes):
            cor = VERDE_ESCURO if i == selecionado else PRETO
            texto = fonte_menu.render(opcao, True, cor)
            TELA.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 250 + i * 60))

        pygame.display.update()
        clock.tick(30)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    selecionado = (selecionado - 1) % len(opcoes)
                elif evento.key == pygame.K_DOWN:
                    selecionado = (selecionado + 1) % len(opcoes)
                elif evento.key == pygame.K_RETURN:
                    return opcoes[selecionado]

# Tela de score
def tela_score(pontos):
    rodando = True
    while rodando:
        if fundo:
            TELA.blit(fundo, (0, 0))
        else:
            TELA.fill(BRANCO)
            
        texto = fonte_menu.render(f"Pontuação: {pontos}", True, PRETO)
        instrucao = fonte.render("Pressione ESC para voltar ao menu", True, PRETO)
        TELA.blit(texto, (LARGURA // 2 - texto.get_width() // 2, ALTURA // 2 - 40))
        TELA.blit(instrucao, (LARGURA // 2 - instrucao.get_width() // 2, ALTURA // 2 + 20))

        pygame.display.update()
        clock.tick(30)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    rodando = False

# Variáveis iniciais do jogo
def iniciar_jogo():
    jogador = pygame.Rect(100, 500, 50, 50)
    vel_x = 5
    vel_y = 0
    gravidade = 0.8
    pulo = -15
    no_chao = False

    plataformas = [
        pygame.Rect(0, 550, 800, 50),
        pygame.Rect(150, 480, 150, 20),
        pygame.Rect(350, 420, 150, 20),
        pygame.Rect(600, 350, 150, 20),
        pygame.Rect(50, 300, 100, 20)
    ]

    moedas = [
        pygame.Rect(170, 440, 30, 30),
        pygame.Rect(380, 380, 30, 30),
        pygame.Rect(620, 310, 30, 30),
        pygame.Rect(70, 260, 30, 30),
        pygame.Rect(250, 520, 30, 30),
        pygame.Rect(500, 520, 30, 30),
        pygame.Rect(700, 520, 30, 30),
        pygame.Rect(430, 460, 30, 30),
        pygame.Rect(670, 390, 30, 30),
        pygame.Rect(100, 260, 30, 30)
    ]

    inimigos = [
        pygame.Rect(500, 510, 50, 50)
    ]
    inimigos_dir = [2]

    pontos = 0
    max_pontos = len(moedas)  # agora 10

    game_over = False
    vitoria = False

    return jogador, vel_x, vel_y, gravidade, pulo, no_chao, plataformas, moedas, inimigos, inimigos_dir, pontos, max_pontos, game_over, vitoria

# Loop principal do jogo
def jogar():
    jogador, vel_x, vel_y, gravidade, pulo, no_chao, plataformas, moedas, inimigos, inimigos_dir, pontos, max_pontos, game_over, vitoria = iniciar_jogo()

    while True:
        clock.tick(60)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        if not game_over and not vitoria:
            # Movimento do jogador
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_LEFT]:
                jogador.x -= vel_x
            if teclas[pygame.K_RIGHT]:
                jogador.x += vel_x
            if teclas[pygame.K_SPACE] and no_chao:
                vel_y = pulo
                no_chao = False

            # Gravidade
            vel_y += gravidade
            jogador.y += vel_y

            # Colisão com plataformas
            no_chao = False
            for plataforma in plataformas:
                if jogador.colliderect(plataforma) and vel_y >= 0:
                    jogador.bottom = plataforma.top
                    vel_y = 0
                    no_chao = True

            # Coletar moedas
            for moeda in moedas[:]:
                if jogador.colliderect(moeda):
                    moedas.remove(moeda)
                    pontos += 1
                    som_coleta.play()

            # Vitória
            if pontos == max_pontos:
                vitoria = True

            # Movimento dos inimigos e colisão
            for i, inimigo in enumerate(inimigos):
                inimigo.x += inimigos_dir[i]
                # Limites do movimento dos inimigos
                if inimigo.left < 400 or inimigo.right > 700:
                    inimigos_dir[i] *= -1

                # Colisão com jogador
                if jogador.colliderect(inimigo):
                    som_gameover.play()
                    game_over = True

        # Desenhar fundo
        if fundo:
            TELA.blit(fundo, (0, 0))
        else:
            TELA.fill(BRANCO)

        # Plataformas
        for plataforma in plataformas:
            pygame.draw.rect(TELA, VERDE, plataforma)

        # Moedas
        for moeda in moedas:
            TELA.blit(moeda_img, (moeda.x, moeda.y))

        # Inimigos
        for inimigo in inimigos:
            TELA.blit(inimigo_img, (inimigo.x, inimigo.y))

        # Jogador
        TELA.blit(jogador_img, (jogador.x, jogador.y))

        # Pontuação
        texto = fonte.render(f"Pontos: {pontos}", True, PRETO)
        TELA.blit(texto, (10, 10))

        # Fim de jogo
        if game_over:
            msg = fonte.render("Game Over! Pressione R para reiniciar", True, VERMELHO)
            TELA.blit(msg, (200, 280))
        elif vitoria:
            msg = fonte.render("Você Venceu! Pressione R para reiniciar", True, VERDE_ESCURO)
            TELA.blit(msg, (200, 280))

        pygame.display.update()

        # Reiniciar
        if game_over or vitoria:
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_r]:
                jogador, vel_x, vel_y, gravidade, pulo, no_chao, plataformas, moedas, inimigos, inimigos_dir, pontos, max_pontos, game_over, vitoria = iniciar_jogo()

        # Permitir voltar ao menu apertando ESC
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_ESCAPE]:
            return pontos

# Programa principal
while True:
    opcao = menu()
    if opcao == "Iniciar":
        pontos = jogar()
    elif opcao == "Score":
        tela_score(pontos if 'pontos' in locals() else 0)
    elif opcao == "Sair":
        pygame.quit()
        sys.exit()
