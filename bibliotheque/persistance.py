import json
from pathlib import Path

from bibliotheque.catalogue import Bibliotheque
from bibliotheque.livre import Livre


def sauvegarder(bibliotheque, chemin):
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
    Path(chemin).write_text(
        json.dumps(donnees, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def charger(chemin):
    """Charge une bibliothèque depuis un fichier JSON."""
    contenu = Path(chemin).read_text(encoding="utf-8")
    donnees = json.loads(contenu)
    bibliotheque = Bibliotheque()
    for entree in donnees:
        livre = Livre(entree["isbn"], entree["titre"], entree["auteur"])
        livre.disponible = entree.get("disponible", True)
        bibliotheque.ajouter(livre)
    return bibliotheque
