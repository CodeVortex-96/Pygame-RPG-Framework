import pygame


class Entity(pygame.sprite.Sprite):

    def __init__(self, pos, size=(28, 28), color=(255, 255, 255)):
        super().__init__()

        self.position = pygame.math.Vector2(pos)

        self.image = pygame.Surface(size, pygame.SRCALPHA)
        self.image.fill(color)

        self.rect = self.image.get_rect(topleft=pos)

    def sync_rect(self):
        self.rect.topleft = (
            round(self.position.x),
            round(self.position.y)
        )
