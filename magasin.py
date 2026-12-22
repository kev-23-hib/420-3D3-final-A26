# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

from abc import ABC, abstractmethod
# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================









class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser()

        return cls._instance

    def _initialiser(self):
        self._ventes = []


    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})


    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux


    def historique(self) -> list:
        return list(self._ventes)

    def ventes_par_employes(self) -> float:
        return sum(enfant.ventes_totales() for enfant in self._enfants)

    def nombre_transactions_par_employe(self) -> int:
            count = 0
            for v in self._ventes:
                if v["employe"] == self._nom:
                    count += 1
            return count






class ComposantVentes(ABC):
    def __init__(self, nom):
        self._nom = nom

    @abstractmethod
    def nom(self) -> str:
        pass

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    def afficher(self, indent: int = 0) -> None:
        pass



class Feuille(ComposantVentes):
    pass


class Composite(ComposantVentes):
    def __init__(self, nom):
        super().__init__(nom)
        self._enfants = []

        
    def nom(self) -> str:
        return self._nom

    def ajouter(self, enfant: ComposantVentes) -> None:
        self._enfants.append(enfant)

    
    def ventes_totales(self) -> float:
        return sum(enfant.ventes_totales() for enfant in self._enfants)

    
    def nombre_transactions(self) -> int:
        return sum(enfant.nombre_transactions() for enfant in self._enfants)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
    




























# ============================================================
# Employe
# ============================================================

class Employe(Feuille, RegistreVentes):
    def __init__(self, nom: str):
        super().__init__(nom)
        

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        return self.ventes_par_employes()

    def nombre_transactions(self) -> int:
        return self.nombre_transactions_par_employe()

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(Composite):
    pass
    
        



# ============================================================
# Region
# ============================================================

class Region(Composite):
    pass



# ============================================================
# Compagnie
# ============================================================

class Compagnie(Composite):
    pass
        




# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":

    ventes = RegistreVentes()
    # Ventes
    ventes.enregistrer("Alice", 59.99, "Jeux vidéo")
    ventes.enregistrer("Alice", 24.50, "Cartes à collectionner")
    ventes.enregistrer("Bob",   89.99, "Jeux vidéo")
    ventes.enregistrer("Carol", 44.00, "Jeux de société")
    ventes.enregistrer("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {ventes.total_par_categorie()}")
    
