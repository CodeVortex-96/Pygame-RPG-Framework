
import math
import pygame


class Projectile(pygame.sprite.Sprite):

    def __init__(
        self,
        pos,
        direction,
        damage=15,
        speed=450,
        max_distance=500,
        owner=None,
        groups=()
    ):
        super().__init__(*groups)

        self.position = pygame.math.Vector2(pos)
        self.direction = pygame.math.Vector2(direction)

        if self.direction.length_squared() == 0:
            raise ValueError(
                "A direção do projétil não pode ser zero."
            )

        self.direction = self.direction.normalize()

        self.damage = damage
        self.speed = speed
        self.max_distance = max_distance

        self.distance_travelled = 0

        self.owner = owner
        self.is_active = True

        # Sprite provisório da flecha
        arrow_image = pygame.Surface(
            (26, 10),
            pygame.SRCALPHA
        )

        # Haste
        pygame.draw.line(
            arrow_image,
            (190, 145, 75),
            (3, 5),
            (20, 5),
            2
        )

        # Ponta
        pygame.draw.polygon(
            arrow_image,
            (220, 220, 210),
            [
                (25, 5),
                (18, 1),
                (18, 9)
            ]
        )

        # Penas
        pygame.draw.polygon(
            arrow_image,
            (180, 65, 55),
            [
                (4, 5),
                (0, 1),
                (7, 4)
            ]
        )

        pygame.draw.polygon(
            arrow_image,
            (180, 65, 55),
            [
                (4, 5),
                (0, 9),
                (7, 6)
            ]
        )

        angle = -math.degrees(
            math.atan2(
                self.direction.y,
                self.direction.x
            )
        )

        self.image = pygame.transform.rotate(
            arrow_image,
            angle
        )

        self.rect = self.image.get_rect(
            center=(
                round(self.position.x),
                round(self.position.y)
            )
        )

    def move(self, dt):
        remaining_distance = (
            self.max_distance - self.distance_travelled
        )

        if remaining_distance <= 0:
            self.destroy()
            return

        movement_distance = min(
            self.speed * dt,
            remaining_distance
        )

        movement = self.direction * movement_distance

        self.position += movement
        self.distance_travelled += movement_distance

        self.rect.center = (
            round(self.position.x),
            round(self.position.y)
        )

        if self.distance_travelled >= self.max_distance:
            self.destroy()

    def check_collision(self, targets, obstacles=None):
        if not self.is_active:
            return

        # Colisão com obstáculos
        if obstacles is not None:
            for obstacle in obstacles:

                if self.rect.colliderect(obstacle.rect):
                    self.destroy()
                    return

        # Colisão com personagens
        for target in targets:

            if target is self.owner:
                continue

            if not target.is_alive:
                continue

            if self.rect.colliderect(target.rect):
                target.take_damage(self.damage)
                self.destroy()
                return

    def update(self, dt, targets, obstacles=None):
        if not self.is_active:
            return

        self.move(dt)

        if not self.is_active:
            return

        self.check_collision(targets, obstacles)

    def destroy(self):
        if not self.is_active:
            return

        self.is_active = False
        self.kill()

