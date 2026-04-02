import json
from models import Dog, Cat

dog1 = Dog("Gavka", 2, "white", "American bulldog")
dog2 = Dog("Sharik", 6, "grey", "Borzoi")
cat1 = Cat("Barsik", 7, "white", "Munchkin")

animals = [dog1, dog2, cat1]

def save_data(animals):
    try:
        data = [{"type": a.__class__.__name__, "name": a.name, "age": a.age, "color": a.color, "breed": getattr(a, "breed", None)} for a in animals]
        with open("data.json", "w") as f:
            json.dump(data, f)
    except Exception as e:
        print("Save error:", e)

def load_data():
    try:
        with open("data.json", "r") as f:
            data = json.load(f)
        result = []
        for d in data:
            if d["type"] == "Dog":
                result.append(Dog(d["name"], d["age"], d["color"], d["breed"]))
            elif d["type"] == "Cat":
                result.append(Cat(d["name"], d["age"], d["color"], d["breed"]))
        return result
    except FileNotFoundError:
        print("Load error: file not found")
        return []
    except Exception as e:
        print("Load error:", e)
        return []

save_data(animals)
loaded = load_data()

for a in loaded:
    print(a)
    print(a.info())
    print(a.speak())
    print()
