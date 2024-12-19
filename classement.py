import tkinter as tk


class Classement:
    """Classe pour gérer la fonctionnalité de classement.

    Attributs:
        nom_fichier (str): Le nom du fichier où les scores sont sauvegardés.
        scores (list): Une liste de tuples contenant les noms et scores.
        fenetre_classement (tk.Toplevel): La fenêtre de classement.
    """

    def __init__(self, nom_fichier="classement.txt"):
        """Initialise un objet Classement avec un nom de fichier donné.

        Args:
            nom_fichier (str): Le nom du fichier où les scores sont sauvegardés. Par défaut "classement.txt".
        """
        self.nom_fichier = nom_fichier
        self.scores = self.charger_scores
        self.fenetre_classement = None

    @property
    def charger_scores(self):
        """Charge les scores à partir du fichier de classement.

        Cette méthode lit le fichier de classement spécifié par l'attribut
        `nom_fichier`, et extrait les scores sous forme de tuples (nom, score).
        Les scores sont triés par ordre décroissant et seules les dix meilleures
        entrées sont conservées.

        Returns:
            list: Une liste triée de tuples contenant les noms et scores. Si le
            fichier de classement n'existe pas, une liste vide est retournée.

        Exemple de contenu du fichier de classement:
            Le fichier `classement.txt` doit avoir le format suivant, avec chaque ligne
            contenant un nom et un score séparés par une virgule:

            John,100
            Alice,30
            Bob,50
            Eve,0
            Charlie,10

        Exemple de sortie:
            Si le fichier `classement.txt` contient les lignes ci-dessus, la méthode
            retournera:

            [('John', 100), ('Bob', 50), ('Alice', 30), ('Charlie', 10), ('Eve', 0)]
        """
        # TODO: À compléter
        classement=[]
        try:
            with open (self.nom_fichier, 'r') as fichier:
                 for ligne in fichier:
                      if ligne:
                           ligne=ligne.strip().split(",")
                           couple=(ligne[0],int(ligne[1]))
                      classement.append(couple)

                 longueur_liste=len(classement)
                 for i in range(longueur_liste):
                     for j in range(0, longueur_liste-i-1):
                          if classement[j][1]< classement[j+1][1]:
                              classement[j],classement[j+1]=classement[j+1],classement[j]
        except FileNotFoundError:
            print("Ce fichier n'existe pas.")
        return classement

    def enregistrer_score(self, nom, score):
        """Enregistre un nouveau score dans le classement.

        Args:
            nom (str): Le nom du joueur.
            score (int): Le score du joueur.
        """
        self.scores.append((nom, score))
        # Tri des scores par ordre décroissant et on conserve que les 10 meilleurs scores
        self.scores = sorted(self.scores, key=lambda x: x[1], reverse=True)[:10]
        with open(self.nom_fichier, "a") as f:
            f.write(f"{nom},{score}\n")

    def afficher(self):
        """Affiche la fenêtre du classement avec les 10 meilleurs scores."""
        # Vérifie si la fenêtre de classement existe et est ouverte
        if (
            self.fenetre_classement is not None
            and self.fenetre_classement.winfo_exists()
        ):
            self.fenetre_classement.lift()  # Ramener la fenêtre au premier plan
            return

        self.fenetre_classement = tk.Toplevel()  # Création d'une nouvelle fenêtre
        self.fenetre_classement.geometry("300x300")
        self.fenetre_classement.title("Classement")
        tk.Label(
            self.fenetre_classement,
            text="Les 10 meilleurs scores",
            font=("Helvetica", 16),
        ).pack(anchor=tk.W, padx=10, pady=10)

        # TODO: À compléter
        # Aide:
        # Vérifier s'il y a des scores à afficher
        #  - Si oui, afficher les numéros de classement (1., 2., 3., etc.), les noms et les scores
        #  - Si aucun score n'est enregistré, afficher un message par défaut
        #    (Ex: -- Aucun score enregistré pour l'instant --)

        classement=self.charger_scores
        if classement:
            for i in range(10):
                 tk.Label(self.fenetre_classement,text=f"{i+1}. {classement[i][0]}: {classement[i][1]}",
                          font=("Helvetica", 16),
                 ).pack(anchor=tk.W, padx=10, pady=10)
        else:
            tk.Label(self.fenetre_classement, text="--Aucun score enregistré pour l'instant--",
                     font=("Helvetica", 16),
                     ).pack(anchor=tk.N, padx=10, pady=10)

