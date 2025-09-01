#Designing your own class
class Dog:
    #class attribute
    species = "Canis familiaris"

    #initializer / instance attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    #instance method
    def description(self):
        return f"{self.name} is {self.age} years old"

    #another instance method
    def speak(self, sound):
        return f"{self.name} says {sound}"
    
    #using constructor to create instances
mikey = Dog("Mikey", 6)
print(mikey.description())  
print(mikey.speak("Woof Woof"))

#adding an inheritance layer to your class to explore polymorphism
class JackRussellTerrier(Dog):
    def speak(self, sound="Arf"):
        return f"{self.name} says {sound}" 
class Dachshund(Dog):
    def speak(self, sound="Woof"):
        return f"{self.name} says {sound}"  
class Bulldog(Dog):
    def speak(self, sound="Gruff"):
        return f"{self.name} says {sound}"
    

  #question 2 Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️)
    # Base Vehicle class
class Vehicle:
    def move(self):
        print("Vehicle is moving")


# Car class overrides move()
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


# Plane class overrides move()
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


# Boat class overrides move()
class Boat(Vehicle):
    def move(self):
        print("Sailing ⛵")


# Demonstrate polymorphism
vehicles = [Car(), Plane(), Boat()]
for vehicle in vehicles:
    vehicle.move()
