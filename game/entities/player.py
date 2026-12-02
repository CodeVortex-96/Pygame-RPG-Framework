
import pygame

from game.entities.character import Character
from game.weapons.sword import Sword
from game.weapons.bow import Bow


class Player(Character):

    def __init__(self, pos, obstacle_sprites, enemy_sprites):
        super().__init__(
            pos=pos,
            health=100,
            attack=20,
            defense=3,
            speed=5,
            size=(28, 28),
            color=(60, 150, 255)
        )

        self.obstacle_sprites = obstacle_sprites
        self.enemy_sprites = enemy_sprites

        self.direction = pygame.math.Vector2()
        self.facing = pygame.math.Vector2(0, 1)

        self.weapons = {
            'sword': Sword(
                damage=20
            ),

            'bow': Bow(
                damage=15
            )
        }

        self.weapon = self.weapons['sword']

    @property
    def attack_hitbox(self):
        return self.weapon.attack_hitbox

    def equip_weapon(self, weapon_name):
        if weapon_name not in self.weapons:
            return False

        if self.weapon is self.weapons[weapon_name]:
            return True

        # Cancela um possível golpe incompleto da espada
        self.weapons['sword'].finish_attack()

        self.weapon = self.weapons[weapon_name]

        return True

    def start_attack(self):
        return self.weapon.attack(self)

    def input(self):
        keys = pygame.key.get_pressed()

        self.direction.x = (
            int(keys[pygame.K_RIGHT])
            - int(keys[pygame.K_LEFT])
        )

        self.direction.y = (
            int(keys[pygame.K_DOWN])
            - int(keys[pygame.K_UP])
        )

        if self.direction.length_squared() > 0:
            self.facing = self.direction.normalize()

    
    def collision(self, axis):
       collision_sprites = list(self.obstacle_sprites)
       collision_sprites.extend(self.enemy_sprites)

       for sprite in collision_sprites:

        if not self.rect.colliderect(sprite.rect):
            continue

        if axis == 'horizontal':

            if self.direction.x > 0:
                self.rect.right = sprite.rect.left

            elif self.direction.x < 0:
                self.rect.left = sprite.rect.right

            self.position.x = self.rect.x

        elif axis == 'vertical':

            if self.direction.y > 0:
                self.rect.bottom = sprite.rect.top

            elif self.direction.y < 0:
                self.rect.top = sprite.rect.bottom

            self.position.y = self.rect.y


    def move(self):
        if self.direction.length_squared() == 0:
            return

        movement = self.direction.normalize() * self.speed

        self.position.x += movement.x
        self.sync_rect()
        self.collision('horizontal')

        self.position.y += movement.y
        self.sync_rect()
        self.collision('vertical')

    def update(self, dt, targets=None):
        if self.is_alive:
            self.input()
            self.move()

            if isinstance(self.weapon, Sword) and targets is not None:
                self.weapon.update(self, targets)

        # Os projéteis continuam ativos mesmo após trocar de arma
        if targets is not None:
            self.weapons['bow'].update_projectiles(
                dt,
                targets,
                self.obstacle_sprites
            )

        if not self.is_alive:
            self.weapons['sword'].finish_attack()

