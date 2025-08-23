class Veterinarian:
    def checkup(self, animal_name):
        print(f"El veterinario está revisando a {animal_name}")



if __name__ == "__main__":
    vet = Veterinarian()
    vet.checkup("Loro (Perico)")
