
import pygame

from game.settings import FPS
from game.entities.player import Player
from game.entities.enemy import Enemy
from game.rendering.camera import CameraGroup
from game.world.level import LEVEL_MAP, build_level


class Jogo:

    def __init__(self, screen):
        self.screen = screen

        self.obstacle_sprites = pygame.sprite.Group()

        self.player_start_pos = build_level(
            LEVEL_MAP,
            self.obstacle_sprites
        )

        # Criamos primeiro o grupo de inimigos
        self.enemies = pygame.sprite.Group()

        # Criamos o inimigo
        self.enemy = Enemy(
            pos=(160, 160),
            obstacle_sprites=self.obstacle_sprites
        )

        self.enemies.add(self.enemy)

        # Criamos o jogador com acesso ao grupo de inimigos
        self.player = Player(
            self.player_start_pos,
            self.obstacle_sprites,
            self.enemies
        )

        self.visible_sprites = CameraGroup(
            self.player,
            self.screen
        )

        self.visible_sprites.add(self.player)
        self.visible_sprites.add(self.obstacle_sprites)
        self.visible_sprites.add(self.enemies)

        self.running = True

    def handle_events(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_j:
                    self.player.start_attack()

                elif event.key == pygame.K_1:
                    self.player.equip_weapon('sword')

                elif event.key == pygame.K_2:
                    self.player.equip_weapon('bow')

    def update(self, dt):
        self.player.update(
            dt,
            self.enemies
        )

        for enemy in self.enemies:
            enemy.update(self.player)

    def draw(self):
        self.visible_sprites.custom_drawn('black')

    def run(self):
        clock = pygame.time.Clock()

        while self.running:
            dt = clock.tick(FPS) / 1000

            self.handle_events()
            self.update(dt)
            self.draw()

            pygame.display.flip()

