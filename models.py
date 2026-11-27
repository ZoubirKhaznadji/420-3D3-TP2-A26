from abc import ABC, abstractmethod

class Composant(ABC):
    """Contrat commun pour tous les produits."""

    @abstractmethod
    def prix_total(self) -> float:
        pass

    @abstractmethod
    def nb_items(self) -> int:
        pass

    @abstractmethod
    def est_bundle(self) -> bool:
        pass

class Feuille(Composant):
    """Produit sans enfants (jeu ou DLC)."""
    pass


class Composite(Composant):
    """Regroupement de produits."""

    def __init__(self):
        self.enfants = []

    def ajouter(self, enfant) -> None:
        self.enfants.append(enfant)


class ProduitNumerique(Feuille):
    """Un jeu ou un DLC individuel."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str):
        self.id = id
        self.nom = nom
        self.description = description
        self.prix = prix
        self.nb_ventes = nb_ventes
        self.image_url = image_url

    def prix_total(self) -> float:
        return self.prix

    def nb_items(self) -> int:
        return 1

    def est_bundle(self) -> bool:
        return False


class Bundle(Composite):
    """Un regroupement de produits numériques ou d'autres bundles."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str, rabais: float = 0.0):
        super().__init__()
        self.id = id
        self.nom = nom
        self.description = description
        self.prix = prix
        self.nb_ventes = nb_ventes
        self.image_url = image_url
        self.rabais = rabais
        

    

    def prix_total(self) -> float:
        total = 0.0
        for enfant in self.enfants:
            total += enfant.prix_total()
        return round(total * (1 - self.rabais), 2)

    def nb_items(self) -> int:
        total = 0
        for enfant in self.enfants:
           total += enfant.nb_items()

        return total

    def est_bundle(self) -> bool:
        return True
