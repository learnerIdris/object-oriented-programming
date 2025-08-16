class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.engine_on = False

    def start_engine(self):
        self.engine_on = True
        print(f"The {self.make} {self.model}'s engine is now on.")

    def display_info(self):
        print(f"--- Vehicle Information ---")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")

    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Car(Vehicle):
    def __init__(self, make, model, year, num_doors):
        super().__init__(make, model, year)
        self.num_doors = num_doors

    def display_info(self):
        super().display_info()
        print(f"Number of doors: {self.num_doors}")

    def move(self):
        print(f"The {self.make} {self.model} is now driving... 🚗")


class Plane(Vehicle):
    """
    A class representing a plane, inheriting from the Vehicle class.
    """
    def move(self):
        print(f"The {self.make} {self.model} is now flying... ✈️")


# A Boat class that also inherits from Vehicle.
class Boat(Vehicle):
    def move(self):
        print(f"The {self.make} {self.model} is now sailing... 🚢")


# Part 2: The Polymorphism Challenge!

def perform_move_action(vehicle):
    print("\n--- Performing a move action ---")
    vehicle.move()


if __name__ == "__main__":
    # Create instances of each specific vehicle class with unique values.
    my_car = Car("Ford", "Focus", 2022, 4)
    my_plane = Plane("Boeing", "747", 1969)
    my_boat = Boat("Catalina", "3000", 2018)

    # Call methods on the specific instances.
    my_car.display_info()
    my_car.start_engine()

    perform_move_action(my_car)
    perform_move_action(my_plane)
    perform_move_action(my_boat)
