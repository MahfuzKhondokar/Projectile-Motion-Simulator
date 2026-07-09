import pygame
import math

from constants import *


class Cannon:

    def __init__(self):

        self.x = 0
        self.y = 0

    def draw(self, screen, angle):

        angle = math.radians(angle)

        start = (
            0,
            HEIGHT - GROUND_HEIGHT
        )

        end = (

            int(CANNON_LENGTH * math.cos(angle)),

            HEIGHT - GROUND_HEIGHT
            - int(CANNON_LENGTH * math.sin(angle))

        )

        pygame.draw.line(
            screen,
            DARK,
            start,
            end,
            10
        )

        pygame.draw.circle(
            screen,
            BLACK,
            start,
            18
        )