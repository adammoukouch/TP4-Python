from abc import ABC, abstractmethod


def numero_valide(numero):
    if not numero.isascii() or not numero.isdigit() or not 13 <= len(numero) <= 19:
        return False
    total = 0
    for i, chiffre in enumerate(reversed(numero)):
        valeur = int(chiffre)
        if i % 2 == 1:
            valeur *= 2
            if valeur > 9:
                valeur -= 9
        total += valeur
    return total % 10 == 0


class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif")
        self._montant = montant

    @abstractmethod
    def payer(self):
        pass

    def montant_formate(self):
        return f"{self._montant:.2f} €"


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not numero_valide(numero):
            raise ValueError("Numéro invalide")
        if not cvv.isdigit() or len(cvv) != 3:
            raise ValueError("CVV invalide")
        self._numero = numero
        self._cvv = cvv

    def payer(self):
        return f"Carte bancaire : {self.montant_formate()}"


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self._email = email
        self._token = token

    def payer(self):
        return f"PayPal : {self.montant_formate()}"


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return f"Crypto {self._reseau} : {self.montant_formate()}"


def traiter_paiements(paiements):
    for paiement in paiements:
        print(paiement.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(32.5, "4242424242424242", "123"),
        CarteBancaire(68, "4242424242424242", "456"),
        PayPal(24.9, "sam@example.com", "demo"),
        PayPal(51, "nora@example.com", "demo"),
        Crypto(90, "wallet_demo_a", "BTC"),
        Crypto(42, "wallet_demo_b", "ETH")
    ]
    traiter_paiements(paiements)
