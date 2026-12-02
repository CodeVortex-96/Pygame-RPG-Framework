
import pygame

from game.entities.character import Character


class Enemy(Character):

    def __init__(self, pos, obstacle_sprites):
        super().__init__(
            pos=pos,
            health=50,
            attack=8,
            defense=1,
            speed=2,
            size=(28, 28),
            color=(220, 60, 60)
        )

        self.obstacle_sprites = obstacle_sprites

        self.detection_range = 180
        self.attack_range = 35

        self.attack_cooldown = 1000
        self.last_attack = 0

        self.direction = pygame.math.Vector2()

    def collision(self, axis):
        for obstacle in self.obstacle_sprites:

            if not self.rect.colliderect(obstacle.rect):
                continue

            if axis == 'horizontal':

                if self.direction.x > 0:
                    self.rect.right = obstacle.rect.left

                elif self.direction.x < 0:
                    self.rect.left = obstacle.rect.right

                self.position.x = self.rect.x

            elif axis == 'vertical':

                if self.direction.y > 0:
                    self.rect.bottom = obstacle.rect.top

                elif self.direction.y < 0:
                    self.rect.top = obstacle.rect.bottom

                self.position.y = self.rect.y

    def update(self, player):
        if not self.is_alive or not player.is_alive:
            return

        enemy_pos = pygame.math.Vector2(self.rect.center)
        player_pos = pygame.math.Vector2(player.rect.center)

        distance = enemy_pos.distance_to(player_pos)

        if distance > self.detection_range:
            return

        if distance > self.attack_range:

            self.direction = player_pos - enemy_pos

            if self.direction.length_squared() == 0:
                return

            self.direction = self.direction.normalize()

            movement = self.direction * self.speed

            self.position.x += movement.x
            self.sync_rect()
            self.collision('horizontal')

            self.position.y += movement.y
            self.sync_rect()
            self.collision('vertical')

        else:
            self.direction.update(0, 0)
            self.attack_player(player)

    def attack_player(self, player):
        current_time = pygame.time.get_ticks()

        if current_time - self.last_attack >= self.attack_cooldown:
            player.take_damage(self.attack)
            self.last_attack = current_time

