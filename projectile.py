import math

from constants import *


class Projectile:

    def __init__(self, speed, angle):

        self.x = 0
        self.y = 0

        self.speed = speed
        self.angle = math.radians(angle)

        self.vx = speed * math.cos(self.angle)
        self.vy = speed * math.sin(self.angle)

        self.active = True

    def update(self, dt):

        if not self.active:
            return

        self.x += self.vx * dt

        self.y += self.vy * dt

        self.vy -= GRAVITY * dt

        if self.y < 0:
            self.y = 0
            self.active = False

    def draw(self, screen):

        import pygame

        sx = int(self.x * PIXELS_PER_METER)

        sy = HEIGHT - GROUND_HEIGHT - int(self.y * PIXELS_PER_METER)

        pygame.draw.circle(
            screen,
            BLUE,
            (sx, sy),
            BALL_RADIUS
        )