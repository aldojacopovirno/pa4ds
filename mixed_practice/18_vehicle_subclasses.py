# Assignment
# Define a Vehicle class with a producer, a model, and a year, and a method
# display_info() that displays them. Create two subclasses that inherit from it:
# Car, with a number of doors and a fuel type, and Motorcycle, with a number of
# wheels and an optional sidecar. Both override display_info() to include their
# own attributes. A car also has a method horn(), which displays "BIP", and a
# motorcycle has a method rev_engine(), which displays a random integer between
# 1000 and 15000 followed by "RPM". Create an object of each class and test all
# the methods.
#
# Solution

from random import randint

MIN_RPM = 1000
MAX_RPM = 15000


class Vehicle:
    def __init__(self, producer: str, model: str, year: int):
        self.producer = producer
        self.model = model
        self.year = year

    def __repr__(self) -> str:
        return f"Vehicle({self.producer!r}, {self.model!r}, {self.year})"

    def display_info(self) -> None:
        """Display the attributes of the vehicle."""
        print(f"Producer: {self.producer}, Model: {self.model}, Year: {self.year}")


class Car(Vehicle):
    def __init__(self, producer: str, model: str, year: int, num_doors: int, fuel_type: str):
        # The Vehicle constructor sets the attributes shared by all the vehicles.
        super().__init__(producer, model, year)
        self.num_doors = num_doors
        self.fuel_type = fuel_type

    def __repr__(self) -> str:
        return (f"Car({self.producer!r}, {self.model!r}, {self.year}, "
                f"{self.num_doors}, {self.fuel_type!r})")

    # Extend the method of the base class instead of writing it again.
    def display_info(self) -> None:
        super().display_info()
        print(f"Number of doors: {self.num_doors}, Fuel type: {self.fuel_type}")

    def horn(self) -> None:
        """Display the sound of the horn."""
        print("BIP")


class Motorcycle(Vehicle):
    def __init__(self, producer: str, model: str, year: int, num_wheels: int, has_sidecar: bool):
        super().__init__(producer, model, year)
        self.num_wheels = num_wheels
        self.has_sidecar = has_sidecar

    def __repr__(self) -> str:
        return (f"Motorcycle({self.producer!r}, {self.model!r}, {self.year}, "
                f"{self.num_wheels}, {self.has_sidecar})")

    def display_info(self) -> None:
        super().display_info()
        sidecar = "Yes" if self.has_sidecar else "No"
        print(f"Number of wheels: {self.num_wheels}, Sidecar: {sidecar}")

    def rev_engine(self) -> None:
        """Display a random engine speed."""
        # Unlike range, randint includes both ends.
        print(f"{randint(MIN_RPM, MAX_RPM)} RPM")


def main() -> None:
    """Show the methods of each class on a sample object."""
    vehicle = Vehicle("Iveco", "Daily", 2020)
    print(f"Vehicle: {vehicle}")
    vehicle.display_info()

    car = Car("Ferrari", "488", 2021, 2, "Gasoline")
    print(f"\nCar: {car}")
    car.display_info()
    car.horn()

    motorcycle = Motorcycle("Ducati", "Panigale", 2023, 2, False)
    print(f"\nMotorcycle: {motorcycle}")
    motorcycle.display_info()
    motorcycle.rev_engine()


if __name__ == "__main__":
    main()
