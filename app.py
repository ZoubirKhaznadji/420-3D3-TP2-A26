from flask import Flask, render_template, request
from catalogue import Catalogue
from strategies_tri import TriParPrix, TriParPopularite, TriParNom
from strategies_affichage import AffichageCompact, AffichageDetaille

app = Flask(__name__)
catalogue = Catalogue("data/catalogue.json")


@app.route("/")
def index():
    tri = request.args.get("tri", "nom")
    affichage = request.args.get("affichage", "compact")

    # ===== AJOUTER DU CODE ICI POUR INSTANCIER VOS STRATÉGIES APRÈS LE REFACTORING =====
    strategies_tri = {
        "prix": TriParPrix(),
        "popularite": TriParPopularite(),
        "nom": TriParNom(),
    }
    strategies_affichage = {
        "compact": AffichageCompact(),
        "detaille": AffichageDetaille(),
    }

    produits = catalogue.afficher_produits(
        strategies_tri[tri],
        strategies_affichage[affichage],
    )

    return render_template(
        "catalogue.html",
        produits=produits,
        tri_actif=tri,
        affichage_actif=affichage,
    )


@app.route("/produit/<int:id>")
def detail(id: int):
    produit = catalogue.obtenir(id)
    if produit is None:
        return "Produit introuvable", 404

    return render_template("produit.html", produit=produit)


if __name__ == "__main__":
    app.run(debug=True)