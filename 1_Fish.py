class Fish:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def swim(self):
        print(f"{self.name} está nadando en el agua")


if __name__ == "__main__":
    fish1 = Fish("Nemo", 1, "Payaso")
    fish1.swim()
