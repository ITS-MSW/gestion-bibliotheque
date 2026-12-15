class Bibliotheque:
    """Catalogue de livres."""

    def __init__(self):
        self._livres = []

    def ajouter(self, livre):
        """Ajoute un livre au catalogue."""
        self._livres.append(livre)

    def rechercher_par_isbn(self, isbn):
        """Retourne le livre correspondant à l'ISBN, ou None."""
        for livre in self._livres:
            if livre.isbn == isbn:
                return livre
        return None

    def rechercher_par_auteur(self, auteur):
        """Retourne les livres dont l'auteur correspond (insensible à la casse)."""
        auteur_normalise = auteur.lower()
        return [livre for livre in self._livres if livre.auteur.lower() == auteur_normalise]

    @property
    def livres(self):
        """Retourne une copie de la liste des livres."""
        return list(self._livres)

    def __len__(self):
        return len(self._livres)

    def rechercher_par_titre(self, mot):
        """Retourne les livres dont le titre contient le mot recherché."""
        mot_normalise = mot.lower()
        return [livre for livre in self._livres if mot_normalise in livre.titre.lower()]

    def nombre_disponibles(self):
        """Retourne le nombre de livres actuellement disponibles."""
        return sum(1 for livre in self._livres if livre.disponible)

    def trier_par_titre(self, inverse=False):
        """Retourne les livres triés par titre."""
        return sorted(self._livres, key=lambda livre: livre.titre, reverse=inverse)

    def supprimer(self, isbn):
        """Supprime le livre d'ISBN donné. Retourne True si un livre a été supprimé."""
        livre = self.rechercher_par_isbn(isbn)
        if livre is None:
            return False
        self._livres.remove(livre)
        return True
