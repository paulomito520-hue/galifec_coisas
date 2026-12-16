
import pygame
import sys
from jogador import jogador
from mundo import mundo

mapa = mundo()
personagem = jogador()
pygame.init()

# Configurações da janela
LARGURA = 1000
ALTURA = 700

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu RPG 2D")

relogio = pygame.time.Clock()

# Cores
PRETO = (0, 0, 0)

# Loop principal
while True:

# Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

# Atualização
    personagem.movimentar()

# Desenho
    tela.fill((0, 0, 0))

    mapa.desenhar(tela)
    personagem.desenhar(tela)

    pygame.display.flip()
    relogio.tick(60)