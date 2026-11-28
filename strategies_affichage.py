from abc import ABC, abstractmethod


class StrategieAffichage(ABC):
    """Classe abstraite pour les stratégies d'affichage.
    Ses classes enfants implémentent la méthode formater() 
    pour formater les produits selon différents niveaux de détails."""

    @abstractmethod
    def formater(self, produit) -> dict:
        pass


class AffichageCompact(StrategieAffichage):
    """Classe concrète qui hérite de StrategieAffichage: nom, prix, image et type (jeu/DLC ou un bundle)."""

    def formater(self, produit) -> dict:
        return {
            "id": produit.id,
            "nom": produit.nom,
            "prix_total": produit.prix_total(),
            "image_url": produit.image_url,
            "est_bundle": produit.est_bundle(),
        }


class AffichageDetaille(StrategieAffichage):
    """Classe concrète qui hérite de StrategieAffichage: ajoute la description, les ventes et les items des bundles."""

    def formater(self, produit) -> dict:
        donnees = {
            "id": produit.id,
            "nom": produit.nom,
            "prix_total": produit.prix_total(),
            "image_url": produit.image_url,
            "description": produit.description,
            "nb_ventes": produit.nb_ventes,
            "est_bundle": produit.est_bundle(),
        }
        if produit.est_bundle():
            donnees["nb_items"] = produit.nb_items()
        return donnees