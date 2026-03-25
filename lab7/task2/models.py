class Animal:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color

    def speak(self):
        return "Animal speaks"

    def info(self):
        return f"{self.name} is {self.age} years old and {self.color}"

    def __str__(self):
        return f"{self.name} ({self.age} years old, {self.color})"





class Dog(Animal):
    def __init__(self, name, age, color, breed):
        super().__init__(name, age, color)
        self.breed = breed

    def speak(self):
        return "Bark"


class Cat(Animal):
    def __init__(self, name, age, color, breed):
        super().__init__(name, age, color)
        self.breed = breed

    def speak(self):
        return "Meow"