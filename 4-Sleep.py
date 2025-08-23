class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sleep(self):
        print(f"{self.name} está durmiendo")



if __name__ == "__main__":
    cat1 = Cat("Michi", 2)
    cat1.sleep()
