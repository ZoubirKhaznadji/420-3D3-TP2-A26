from abc import ABC, abstractmethod


class StrategieTri(ABC):
    """Classe abstraite pour les stratégies de tri. 
    Ses classes enfants implémentent la méthode trier() 
    pour trier les produits selon différents critères."""

    @abstractmethod
    def trier(self, produits: list) -> list:
        pass


class TriParPrix(StrategieTri):
    """Classe concrète qui hérite de StrategieTri: prix croissant."""

    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.prix_total())


class TriParPopularite(StrategieTri):
    """Classe concrète qui hérite de StrategieTri: nombre de ventes décroissant."""

    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.nb_ventes, reverse=True)


class TriParNom(StrategieTri):
    """Classe concrète qui hérite de StrategieTri: ordre alphabétique."""

    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.nom.lower())