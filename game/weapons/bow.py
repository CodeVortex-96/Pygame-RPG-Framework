
import pygame

from game.weapons.weapon import Weapon
from game.weapons.projectile import Projectile


class Bow(Weapon):

    def __init__(
        self,
        damage=15,
        cooldown=550,
        projectile_speed=450,
        projectile_range=500
    ):
        super().__init__(
            damage=damage,
            cooldown=cooldown
        )

        self.projectile_speed = projectile_speed
        self.projectile_range = projectile_range

        self.projectiles = pygame.sprite.Group()

    def attack(self, owner):
        if not owner.is_alive or not self.can_attack():
            return False

        direction = owner.facing.copy()

        if direction.length_squared() == 0:
            return False

        projectile = Projectile(
            pos=owner.rect.center,
            direction=direction,
            damage=self.damage,
            speed=self.projectile_speed,
            max_distance=self.projectile_range,
            owner=owner,
            groups=(self.projectiles,)
        )

        self.last_attack = pygame.time.get_ticks()

        return projectile

    def update_projectiles(self, dt, targets, obstacles=None):
        for projectile in list(self.projectiles):
            projectile.update(
                dt,
                targets,
                obstacles
            )

    def draw(
        self,
        surface,
        owner,
        camera_offset,
        equipped=False
    ):
        # Desenha o arco somente quando equipado
        if equipped and owner.is_alive:

            facing = owner.facing.copy()

            if facing.length_squared() == 0:
                facing = pygame.math.Vector2(0, 1)

            perpendicular = pygame.math.Vector2(
                -facing.y,
                facing.x
            )

            center = pygame.math.Vector2(
                owner.rect.center
            ) + facing * 7

            point_a = center - perpendicular * 13
            point_b = center + perpendicular * 13

            control = center + facing * 15

            # Curva de Bézier quadrática
            bow_points = []

            for i in range(13):
                t = i / 12

                point = (
                    (1 - t) ** 2 * point_a
                    + 2 * (1 - t) * t * control
                    + t ** 2 * point_b
                )

                screen_point = (
                    round(point.x - camera_offset.x),
                    round(point.y - camera_offset.y)
                )

                bow_points.append(screen_point)

            # Corpo do arco
            pygame.draw.lines(
                surface,
                (145, 85, 40),
                False,
                bow_points,
                4
            )

            # Corda
            string_a = (
                round(point_a.x - camera_offset.x),
                round(point_a.y - camera_offset.y)
            )

            string_b = (
                round(point_b.x - camera_offset.x),
                round(point_b.y - camera_offset.y)
            )

            pygame.draw.line(
                surface,
                (220, 210, 185),
                string_a,
                string_b,
                1
            )

        # Desenha os projéteis independentemente da arma equipada
        for projectile in self.projectiles:

            screen_rect = projectile.rect.move(
                -round(camera_offset.x),
                -round(camera_offset.y)
            )

            surface.blit(
                projectile.image,
                screen_rect
            )

            # Visualização da hitbox real
            pygame.draw.rect(
                surface,
                (40, 220, 255),
                screen_rect,
                1
            )

