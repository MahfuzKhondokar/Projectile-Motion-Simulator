import pygame

from constants import *


class UI:

    def __init__(self):

        pygame.font.init()

        self.titleFont = pygame.font.SysFont(
            "Arial",
            38,
            True
        )

        self.font = pygame.font.SysFont(
            "Arial",
            24
        )

    def draw_background(self, screen):

        screen.fill(SKY)

        pygame.draw.rect(

            screen,

            GRASS,

            (
                0,
                HEIGHT - GROUND_HEIGHT,
                WIDTH,
                GROUND_HEIGHT
            )

        )

    def draw_info(

            self,
            screen,
            speed,
            angle,
            distance,
            target_height

    ):

        texts = [

            f"Speed : {speed:.2f} m/s",

            f"Angle : {angle:.2f}°",

            f"Target Distance : {distance:.2f} m",

            f"Target Height : {target_height:.2f} m"

        ]

        y = 15

        for txt in texts:

            surface = self.font.render(
                txt,
                True,
                BLACK
            )

            screen.blit(
                surface,
                (15, y)
            )

            y += 30

    def draw_result(

            self,
            screen,
            hit,
            speed_needed,
            angle_needed

    ):

        if hit:

            color = GREEN

            title = "🎉 Congratulations! Target Hit!"

        else:

            color = RED

            title = "❌ Target Missed"

        surface = self.titleFont.render(
            title,
            True,
            color
        )

        rect = surface.get_rect(
            center=(WIDTH // 2, 40)
        )

        screen.blit(surface, rect)

        if not hit:

            y = 90

            if speed_needed is not None:

                txt = self.font.render(

                    f"Required Speed : {speed_needed:.2f} m/s",

                    True,

                    BLACK

                )

                screen.blit(txt, (20, y))

                y += 35

            if angle_needed is not None:

                txt = self.font.render(

                    f"Required Angle : {angle_needed:.2f}°",

                    True,

                    BLACK

                )

                screen.blit(txt, (20, y))

                y += 35

            txt = self.font.render(

                "Press R to Restart",

                True,

                (0, 0, 150)

            )

            screen.blit(txt, (20, y))