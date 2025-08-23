class Eagle:
    def __init__(self, name, age, altitude=0):
        self.name = name
        self.age = age
        self.altitude = altitude

    def show_altitude(self):
        print(f"{self.name} está volando a {self.altitude} metros")



if __name__ == "__main__":
    eagle1 = Eagle("Águila", 6, 1200)
    eagle1.show_altitude()
