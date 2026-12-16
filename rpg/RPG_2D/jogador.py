
import pygame

class jogador:

    def __init__(self):
        # Posição no mapa
        self.x = 7
        self.y = 7

        self.velocidade = 3


    def movimentar(self):
        teclas = pygame.key.get_pressed()

        velocidade = self.velocidade / 60

        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            self.y -= velocidade

        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            self.y += velocidade

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            self.x -= velocidade

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            self.x += velocidade

    # Limites do mapa
        self.x = max(0, min(self.x, 14))
        self.y = max(0, min(self.y, 14))

    def desenhar(self, tela):

        # Conversão para coordenadas isométricas
        iso_x = (self.x - self.y) * 32 + 500
        iso_y = (self.x + self.y) * 16 + 100

        # Corpo provisório
        pygame.draw.rect(
            tela,
            (40, 80, 220),
            (iso_x - 10, iso_y - 28, 20, 28)
        )

        # Cabeça
        pygame.draw.rect(
            tela,
            (230, 180, 130),
            (iso_x - 8, iso_y - 42, 16, 16)
        )
