class Parrot:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def talk(self, phrase):
        print(f"{self.name} dice: '{phrase}'")



if __name__ == "__main__":
    parrot1 = Parrot("Loro", 4)
    parrot1.talk("Hola")
