class Owner:
    def __init__(self, name):
        self.name = name
        self.pets = []

    def add_pet(self, pet_name):
        self.pets.append(pet_name)

    def feed_pets(self):
        for pet in self.pets:
            print(f"{self.name} alimentó a {pet}")



if __name__ == "__main__":
    owner = Owner("Jesús")
    owner.add_pet("Firulais (Perro)")
    owner.add_pet("Michi (Gato)")
    owner.feed_pets()
