from abc import ABC, abstractmethod
import math


class Forme(ABC):
    def verifier_dimension(self, valeur):
        if valeur <= 0:
            raise ValueError("La dimension doit être positive")
        return valeur

    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        nom = type(self).__name__
        surface = self.aire()
        return f"{nom} – aire : {surface:.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = self.verifier_dimension(rayon)

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = self.verifier_dimension(largeur)
        self.hauteur = self.verifier_dimension(hauteur)

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = self.verifier_dimension(base)
        self.hauteur = self.verifier_dimension(hauteur)

    def aire(self):
        return 0.5 * self.base * self.hauteur


if __name__ == "__main__":
    formes = [Cercle(2.5), Rectangle(3, 7), Triangle(8, 3)]
    for forme in formes:
        print(forme)
