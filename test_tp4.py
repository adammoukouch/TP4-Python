import unittest

from animaux import Chien, Chat, Vache, Robot
from formes import Forme, Cercle, Rectangle, Triangle
from paiements import Paiement, CarteBancaire, PayPal, Crypto


class TestAnimaux(unittest.TestCase):
    def test_sons(self):
        animaux = [Chien(), Chat(), Vache(), Robot()]
        sons = [animal.parler() for animal in animaux]
        self.assertEqual(sons, ["Ouaf !", "Miaou !", "Meuh !", "Bonjour !"])


class TestFormes(unittest.TestCase):
    def test_aires(self):
        self.assertAlmostEqual(Cercle(2).aire(), 12.56637, places=4)
        self.assertEqual(Rectangle(3, 7).aire(), 21)
        self.assertEqual(Triangle(8, 3).aire(), 12)

    def test_dimension_invalide(self):
        with self.assertRaises(ValueError):
            Cercle(0)
        with self.assertRaises(ValueError):
            Rectangle(3, -1)

    def test_forme_abstraite(self):
        with self.assertRaises(TypeError):
            Forme()


class TestPaiements(unittest.TestCase):
    def test_messages(self):
        paiements = [
            CarteBancaire(12, "4242424242424242", "123"),
            PayPal(20, "test@example.com", "demo"),
            Crypto(8, "demo", "BTC")
        ]
        messages = [paiement.payer() for paiement in paiements]
        self.assertEqual(messages, [
            "Carte bancaire : 12.00 €",
            "PayPal : 20.00 €",
            "Crypto BTC : 8.00 €"
        ])

    def test_montant_invalide(self):
        with self.assertRaises(ValueError):
            PayPal(0, "test@example.com", "demo")

    def test_paiement_abstrait(self):
        with self.assertRaises(TypeError):
            Paiement(10)


if __name__ == "__main__":
    unittest.main()
