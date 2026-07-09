import pygame

from constants import *


class Target:

    def __init__(self, distance, height):

        self.distance = distance
        self.height = height

    def draw(self, screen):

        x = int(self.distance * PIXELS_PER_METER)

        y = HEIGHT - GROUND_HEIGHT - int(self.height * PIXELS_PER_METER)

        pygame.draw.circle(
            screen,
            RED,
            (x, y),
            TARGET_RADIUS
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (x, y),
            TARGET_RADIUS - 5
        )

        pygame.draw.circle(
            screen,
            RED,
            (x, y),
            TARGET_RADIUS - 10
        )

    def hit(self, projectile):

        dx = projectile.x - self.distance
        dy = projectile.y - self.height

        distance = (dx ** 2 + dy ** 2) ** 0.5

        return distance <= TARGET_RADIUS / PIXELS_PER_METER