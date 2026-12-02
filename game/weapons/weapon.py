
class Weapon:

    def __init__(self, damage, cooldown):
        self.damage = damage
        self.cooldown = cooldown

        self.last_attack = -cooldown
        self.is_attacking = False

        self.attack_hitbox = None
        self.attack_targets_hit = set()

    def can_attack(self):
        import pygame

        current_time = pygame.time.get_ticks()

        return (
            not self.is_attacking
            and current_time - self.last_attack >= self.cooldown
        )

    def finish_attack(self):
        self.is_attacking = False
        self.attack_hitbox = None

