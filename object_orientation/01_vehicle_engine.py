# Assignment
# Create a Vehicle class with a number of wheels, a fuel type, a seating
# capacity, and a maximum velocity, all with sensible default values. A vehicle
# also has an engine, which is an object of a separate Engine class that stores
# the engine type. Give both classes a __str__() method and display a vehicle
# created with the default values and one created with custom values.
#
# Solution

class Engine:
    def __init__(self, engine_type: str):
        self.engine_type = engine_type

    def __str__(self) -> str:
        return f"{self.engine_type} engine"


class Vehicle:
    def __init__(self, wheels: int = 4, fuel_type: str = "petrol",
                 seating_capacity: int = 5, max_velocity: int = 180,
                 engine_type: str = "V8"):
        self.wheels = wheels
        self.fuel_type = fuel_type
        self.seating_capacity = seating_capacity
        self.max_velocity = max_velocity

        # Composition: the vehicle builds and owns its own Engine object.
        self.engine = Engine(engine_type)

    def __str__(self) -> str:
        # The f-string calls Engine.__str__() to display the engine.
        return (f"Vehicle: {self.wheels} wheels, {self.fuel_type}, "
                f"{self.seating_capacity} seats, max {self.max_velocity} km/h, "
                f"{self.engine}")


car = Vehicle()
scooter = Vehicle(wheels=2, fuel_type="electric", seating_capacity=2,
                  max_velocity=45, engine_type="electric motor")

print(car)
print(scooter)
