
import pygame

from game.rendering.health_bar import HealthBar


class CameraGroup(pygame.sprite.Group):

    def __init__(self, player, display_surface):
        super().__init__()

        self.display_surface = display_surface
        self.offset = pygame.math.Vector2()

        self.half_w = display_surface.get_width() // 2
        self.half_h = display_surface.get_height() // 2

        self.player = player

        self.health_bar = HealthBar()

    def center_target_camera(self):
        self.offset.x = self.player.rect.centerx - self.half_w
        self.offset.y = self.player.rect.centery - self.half_h

    def custom_drawn(self, background_color):
        self.center_target_camera()
        self.display_surface.fill(background_color)

        sprites = sorted(
            self.sprites(),
            key=lambda sprite: sprite.rect.centery
        )

        # Desenha personagens e cenário
        for sprite in sprites:
            offset_pos = sprite.rect.topleft - self.offset

            self.display_surface.blit(
                sprite.image,
                offset_pos
            )

        # Hitbox da espada
        hitbox = self.player.attack_hitbox

        if hitbox is not None:

            hitbox_screen = hitbox.move(
                -round(self.offset.x),
                -round(self.offset.y)
            )

            pygame.draw.rect(
                self.display_surface,
                (255, 220, 40),
                hitbox_screen,
                2
            )

        # Renderização das armas
        for weapon in self.player.weapons.values():

            if hasattr(weapon, 'draw'):
                weapon.draw(
                    self.display_surface,
                    self.player,
                    self.offset,
                    equipped=(self.player.weapon is weapon)
                )

        # Barras de vida
        for sprite in sprites:
            if hasattr(sprite, 'max_health'):
                self.health_bar.draw(
                    self.display_surface,
                    sprite,
                    self.offset
                )

