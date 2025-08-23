class Bird:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def migrate(self):
        print(f"{self.name} está migrando a otro lugar")



if __name__ == "__main__":
    bird1 = Bird("Golondrina", 2)
    bird1.migrate()
