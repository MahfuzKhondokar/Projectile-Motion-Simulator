import math

from constants import GRAVITY


class Physics:

    @staticmethod
    def height(speed, angle, x):

        theta = math.radians(angle)

        if speed <= 0:
            return None

        if math.cos(theta) == 0:
            return None

        y = (
                x * math.tan(theta)
                - (GRAVITY * x * x)
                / (2 * speed * speed * math.cos(theta) ** 2)
        )

        return y

    @staticmethod
    def flight_time(speed, angle):

        theta = math.radians(angle)

        return (2 * speed * math.sin(theta)) / GRAVITY

    @staticmethod
    def maximum_height(speed, angle):

        theta = math.radians(angle)

        return (speed * math.sin(theta)) ** 2 / (2 * GRAVITY)

    @staticmethod
    def projectile_range(speed, angle):

        theta = math.radians(angle)

        return (speed * speed * math.sin(2 * theta)) / GRAVITY

    @staticmethod
    def required_speed(distance, target_height, angle):

        theta = math.radians(angle)

        denominator = 2 * (math.cos(theta) ** 2) * (
                distance * math.tan(theta) - target_height
        )

        if denominator <= 0:
            return None

        value = (GRAVITY * distance * distance) / denominator

        if value < 0:
            return None

        return math.sqrt(value)

    @staticmethod
    def required_angle(speed, distance, target_height):

        v = speed
        g = GRAVITY

        inside = v ** 4 - g * (
                g * distance ** 2 +
                2 * target_height * v ** 2
        )

        if inside < 0:
            return None

        theta = math.atan(
            (
                    v ** 2 -
                    math.sqrt(inside)
            ) /
            (g * distance)
        )

        return math.degrees(theta)