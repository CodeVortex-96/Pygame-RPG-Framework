
import pygame

from game.weapons.weapon import Weapon


class Sword(Weapon):

    def __init__(
        self,
        damage=20,
        cooldown=420,
        duration=240,
        active_start=70,
        active_end=160,
        attack_range=25
    ):
        super().__init__(
            damage=damage,
            cooldown=cooldown
        )

        self.duration = duration
        self.active_start = active_start
        self.active_end = active_end
        self.attack_range = attack_range

        self.started_at = 0
        self.attack_facing = pygame.math.Vector2(0, 1)

    def attack(self, owner):
        if not owner.is_alive or not self.can_attack():
            return False

        current_time = pygame.time.get_ticks()

        self.is_attacking = True
        self.started_at = current_time
        self.last_attack = current_time

        self.attack_facing = owner.facing.copy()

        self.attack_targets_hit.clear()
        self.attack_hitbox = None

        return True

    def create_hitbox(self, owner):
        if abs(self.attack_facing.x) > abs(self.attack_facing.y):
            hitbox_size = (36, 30)
        else:
            hitbox_size = (30, 36)

        hitbox = pygame.Rect(
            0,
            0,
            hitbox_size[0],
            hitbox_size[1]
        )

        hitbox.center = (
            round(
                owner.rect.centerx
                + self.attack_facing.x * self.attack_range
            ),
            round(
                owner.rect.centery
                + self.attack_facing.y * self.attack_range
            )
        )

        return hitbox

    def update(self, owner, targets):
        if not self.is_attacking:
            return

        elapsed = pygame.time.get_ticks() - self.started_at

        if elapsed >= self.duration:
            self.finish_attack()
            return

        if not self.active_start <= elapsed <= self.active_end:
            self.attack_hitbox = None
            return

        self.attack_hitbox = self.create_hitbox(owner)

        for target in targets:

            if not target.is_alive:
                continue

            if target in self.attack_targets_hit:
                continue

            if self.attack_hitbox.colliderect(target.rect):
                target.take_damage(self.damage)
                self.attack_targets_hit.add(target)

