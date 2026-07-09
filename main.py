from simulation import Simulation


def get_positive_float(prompt):

    while True:

        try:

            value = float(input(prompt))

            if value <= 0:
                print("Please enter a value greater than 0.\n")
                continue

            return value

        except ValueError:

            print("Invalid input. Please enter a number.\n")


def get_angle():

    while True:

        try:

            angle = float(input("Enter launch angle (degrees): "))

            if angle <= 0 or angle >= 90:

                print("Angle must be between 1 and 89 degrees.\n")

                continue

            return angle

        except ValueError:

            print("Invalid input.\n")


def main():

    print("=" * 50)
    print("        PROJECTILE MOTION SIMULATOR")
    print("=" * 50)

    speed = get_positive_float(
        "Enter launch speed (m/s): "
    )

    angle = get_angle()

    target_distance = get_positive_float(
        "Enter target distance (m): "
    )

    target_height = get_positive_float(
        "Enter target height (m): "
    )

    print("\nLaunching Simulation...\n")

    simulation = Simulation(
        speed,
        angle,
        target_distance,
        target_height
    )

    simulation.run()


if __name__ == "__main__":
    main()