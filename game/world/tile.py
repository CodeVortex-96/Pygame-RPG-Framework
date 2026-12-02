
import pygame

from game.settings import TILE_SIZE


class Tile(pygame.sprite.Sprite):

    def __init__(self, pos, groups):
        super().__init__(groups)

        self.image = pygame.Surface(
            (TILE_SIZE, TILE_SIZE)
        )

        self.image.fill((75, 75, 85))

        self.rect = self.image.get_rect(topleft=pos)

