import csv


def exporter_csv(bibliotheque, chemin):
    """Exporte le catalogue de la bibliothèque au format CSV."""
    with open(chemin, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.writer(fichier)
        writer.writerow(["isbn", "titre", "auteur", "disponible"])
        for livre in bibliotheque.livres:
            writer.writerow([livre.isbn, livre.titre, livre.auteur, livre.disponible])
