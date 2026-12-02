
import pygame


class HealthBar:

    def __init__(
        self,
        width=40,
        height=5,
        background_color=(100, 35, 35),
        health_color=(60, 220, 90)
    ):
        self.width = width
        self.height = height

        self.background_color = background_color
        self.health_color = health_color

    def draw(self, surface, character, camera_offset):
        if not character.is_alive:
            return

        health_ratio = (
            character.health / character.max_health
        )

        x = character.rect.centerx - self.width // 2
        y = character.rect.top - 10

        screen_position = (
            round(x - camera_offset.x),
            round(y - camera_offset.y)
        )

        background_rect = pygame.Rect(
            *screen_position,
            self.width,
            self.height
        )

        health_width = round(
            self.width * health_ratio
        )

        health_rect = pygame.Rect(
            background_rect.x,
            background_rect.y,
            health_width,
            self.height
        )

        pygame.draw.rect(
            surface,
            self.background_color,
            background_rect
        )

        pygame.draw.rect(
            surface,
            self.health_color,
            health_rect
        )

