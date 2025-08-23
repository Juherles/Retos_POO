class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def show_animals(self):
        print("Animales en el zoológico:")
        for animal in self.animals:
            print(f"- {animal}")



if __name__ == "__main__":
    zoo = Zoo()
    zoo.add_animal("Perro - Rocky")
    zoo.add_animal("Gato - Michi")
    zoo.show_animals()

