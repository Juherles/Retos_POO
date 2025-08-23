class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def compare_age(self, other_dog):
        if self.age > other_dog.age:
            print(f"{self.name} es mayor que {other_dog.name}.")
        elif self.age < other_dog.age:
            print(f"{other_dog.name} es mayor que {self.name}.")
        else:
            print(f"{self.name} y {other_dog.name} tienen la misma edad.")



if __name__ == "__main__":
    dog1 = Dog("Firulais", 5)
    dog2 = Dog("Rocky", 3)
    dog1.compare_age(dog2)
