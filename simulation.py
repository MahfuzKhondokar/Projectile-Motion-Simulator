import pygame

from constants import *
from projectile import Projectile
from cannon import Cannon
from target import Target
from physics import Physics
from ui import UI


class Simulation:

    def __init__(self,
                 speed,
                 angle,
                 target_distance,
                 target_height):

        pygame.init()

        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )

        pygame.display.set_caption(
            "Projectile Simulator"
        )

        self.clock = pygame.time.Clock()

        self.ui = UI()

        self.speed = speed
        self.angle = angle

        self.projectile = Projectile(
            speed,
            angle
        )

        self.target = Target(
            target_distance,
            target_height
        )

        self.cannon = Cannon()

        self.hit = False
        self.finished = False

        self.trail = []

    def reset(self):

        self.projectile = Projectile(
            self.speed,
            self.angle
        )

        self.hit = False
        self.finished = False

        self.trail.clear()

    def draw_trail(self):

        if len(self.trail) < 2:
            return

        for point in self.trail:

            pygame.draw.circle(
                self.screen,
                (0, 0, 120),
                point,
                2
            )

    def update(self):

        if self.finished:
            return

        self.projectile.update(
            1 / FPS
        )

        px = int(
            self.projectile.x *
            PIXELS_PER_METER
        )

        py = int(
            HEIGHT -
            GROUND_HEIGHT -
            self.projectile.y *
            PIXELS_PER_METER
        )

        self.trail.append(
            (px, py)
        )

        if self.target.hit(
                self.projectile
        ):

            self.hit = True
            self.finished = True

        if not self.projectile.active:

            self.finished = True

    def draw(self):

        self.ui.draw_background(
            self.screen
        )

        self.cannon.draw(
            self.screen,
            self.angle
        )

        self.target.draw(
            self.screen
        )

        self.draw_trail()

        self.projectile.draw(
            self.screen
        )

        self.ui.draw_info(

            self.screen,

            self.speed,

            self.angle,

            self.target.distance,

            self.target.height

        )

        if self.finished:

            speed_needed = Physics.required_speed(

                self.target.distance,

                self.target.height,

                self.angle

            )

            angle_needed = Physics.required_angle(

                self.speed,

                self.target.distance,

                self.target.height

            )

            self.ui.draw_result(

                self.screen,

                self.hit,

                speed_needed,

                angle_needed

            )

    def run(self):

        running = True

        while running:

            self.clock.tick(FPS)

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_r:

                        self.reset()

            self.update()

            self.draw()

            pygame.display.flip()

        pygame.quit()