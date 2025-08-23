class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def fetch(self, obj):
        print(f"{self.name} trajo la {obj}")


if __name__ == "__main__":
    dog1 = Dog("Firulais", 5)
    dog1.fetch("pelota")
