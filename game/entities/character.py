
from game.entities.entity import Entity


class Character(Entity):

    def __init__(
        self,
        pos,
        health=100,
        attack=10,
        defense=0,
        speed=5,
        size=(28, 28),
        color=(255, 255, 255)
    ):
        super().__init__(pos, size, color)

        self.max_health = health
        self.health = health

        self.attack = attack
        self.defense = defense
        self.speed = speed

        self.is_alive = True

    def take_damage(self, damage):
        if not self.is_alive:
            return 0

        actual_damage = max(0, damage - self.defense)

        self.health = max(0, self.health - actual_damage)

        if self.health == 0:
            self.die()

        return actual_damage

    def heal(self, amount):
        if not self.is_alive:
            return 0

        previous_health = self.health

        self.health = min(
            self.max_health,
            self.health + max(0, amount)
        )

        return self.health - previous_health

    def die(self):
        if not self.is_alive:
            return

        self.is_alive = False

