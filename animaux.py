class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:
    def parler(self):
        return "Bonjour !"


def faire_parler(animal, repetitions=1):
    son = animal.parler()
    for _ in range(repetitions):
        print(son)


if __name__ == "__main__":
    animaux = [Chat(), Chien(), Vache(), Robot(), Chien()]
    for animal in animaux:
        faire_parler(animal)
