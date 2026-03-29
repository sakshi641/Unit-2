# Base Class
class Vehicle:
    def move(self):
        print("Vehicle is moving")


# Subclass 1
class Car(Vehicle):
    def move(self):   # Overriding method
        print("Driving on the road")


# Subclass 2
class Bicycle(Vehicle):
    def move(self):   # Overriding method
        print("Pedaling on the road")


# Creating objects
car1 = Car()
bike1 = Bicycle()

# Polymorphism demonstration
car1.move()
bike1.move()