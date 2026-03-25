from models import Animal, Dog, Cat

dog1 = Dog("Gavka", 2, "white", "American bulldog")
dog2 = Dog("Sharik", 6, "grey", "Borzoi")
cat1 = Cat("Barsik", 7, "white", "Munchkin")

animals = [dog1, dog2, cat1]

for animal in animals:
    print(animal)
    print(animal.info())
    print(animal.speak())
    print()
