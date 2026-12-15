import json

from bibliotheque.catalogue import Bibliotheque
from bibliotheque.livre import Livre


def sauvegarder_json(bibliotheque, chemin):
    """Enregistre le catalogue de la bibliothèque au format JSON."""
    donnees = [
        {
            "isbn": livre.isbn,
            "titre": livre.titre,
            "auteur": livre.auteur,
            "disponible": livre.disponible,
        }
        for livre in bibliotheque.livres
    ]
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=2)


def charger_json(chemin):
    """Charge une bibliothèque depuis un fichier JSON."""
    with open(chemin, encoding="utf-8") as fichier:
        donnees = json.load(fichier)
    bibliotheque = Bibliotheque()
    for entree in donnees:
        livre = Livre(entree["isbn"], entree["titre"], entree["auteur"])
        livre.disponible = entree.get("disponible", True)
        bibliotheque.ajouter(livre)
    return bibliotheque


sauvegarder = sauvegarder_json
charger = charger_json
