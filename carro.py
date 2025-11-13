import pygame
import random

# ---------------- INICIALIZAÇÃO ----------------
pygame.init()
pygame.mixer.init()  # inicializa o som

# ---------------- JANELA ----------------
LARGURA = 500
ALTURA = 600
janela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Carro na Estrada")   # <--- CORRETO: set_caption

relogio = pygame.time.Clock()

# ---------------- JOGADOR ----------------
carro = pygame.Rect(LARGURA//2 - 20, ALTURA - 100, 40, 70)
vel_carro = 7

# ---------------- OBSTÁCULOS ----------------
obstaculos = []
contador = 0
pontuacao = 0

# ---------------- CORES ----------------
COR_FUNDO = (25, 25, 25)
COR_CARRO = (220, 30, 30)
COR_OBS = (0, 170, 255)
COR_TEXTO = (255, 255, 255)

# ---------------- SOM DE MOTOR REAL ----------------
# Verifique se o arquivo está na mesma pasta e com o nome exato abaixo.
try:
    som_motor = pygame.mixer.Sound("4pie2mnbmtp-car-sfx-10.mp3")
    som_motor.set_volume(0.4)
    som_motor.play(-1)  # loop infinito
except Exception as e:
    print("⚠️ Erro ao carregar o som:", e)
    som_motor = None

# ---------------- LOOP PRINCIPAL ----------------
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Controles do jogador
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_ESCAPE]:
        rodando = False
    if teclas[pygame.K_LEFT] and carro.x > 0:
        carro.x -= vel_carro
    if teclas[pygame.K_RIGHT] and carro.x < LARGURA - carro.width:
        carro.x += vel_carro

    # Gera novos obstáculos
    contador += 1
    if contador >= 40:
        contador = 0
        x = random.randint(0, LARGURA - 30)
        obstaculos.append(pygame.Rect(x, -50, 30, 50))

    # Move obstáculos e remove os que saíram da tela
    for obs in obstaculos[:]:
        obs.y += 6
        if obs.y > ALTURA:
            obstaculos.remove(obs)
            pontuacao += 1

    # Checa colisão
    for obs in obstaculos:
        if carro.colliderect(obs):
            rodando = False

    # ---------------- DESENHO NA TELA ----------------
    janela.fill(COR_FUNDO)
    pygame.draw.rect(janela, COR_CARRO, carro, border_radius=8)

    for obs in obstaculos:
        pygame.draw.rect(janela, COR_OBS, obs, border_radius=6)

    fonte = pygame.font.Font(None, 36)
    texto = fonte.render(f"Pontuação: {pontuacao}", True, COR_TEXTO)
    janela.blit(texto, (10, 10))

    pygame.display.update()
    relogio.tick(60)

# ---------------- ENCERRAMENTO ----------------
if som_motor:
    som_motor.stop()
pygame.quit()
print(f"GAME OVER! Pontuação final: {pontuacao}")

