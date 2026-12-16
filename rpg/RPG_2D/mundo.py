
import pygame

class mundo:

    def __init__(self):
        self.largura_mapa = 15
        self.altura_mapa = 15

        self.tamanho_x = 64
        self.tamanho_y = 32

    def desenhar(self, tela):

        for y in range(self.altura_mapa):
            for x in range(self.largura_mapa):

                # Converter coordenadas para isométricas
                iso_x = (x - y) * self.tamanho_x // 2
                iso_y = (x + y) * self.tamanho_y // 2

                # Posicionar no centro da tela
                iso_x += 500
                iso_y += 100

                pontos = [
                    (iso_x, iso_y),
                    (iso_x + 32, iso_y + 16),
                    (iso_x, iso_y + 32),
                    (iso_x - 32, iso_y + 16)
                ]

                pygame.draw.polygon(
                    tela,
                    (65, 150, 65),
                    pontos
                )

                pygame.draw.polygon(
                    tela,
                    (35, 90, 35),
                    pontos,
                    1
                )
