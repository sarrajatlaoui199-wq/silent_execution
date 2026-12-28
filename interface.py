
"""Fenêtre principale, décorations et connexion avec la simulation."""

import random
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

from calculator import Calculatrice

SAPIN, PANNEAU = "#0B3D2E", "#12503C"
ROUGE, VERT, OR, CREME = "#B3202E", "#1E8A4C", "#E8B93C", "#FFF6E3"
VERT_CLAIR, ROUGE_CLAIR, BRUN = "#CDEFD6", "#FFD3D3", "#6B4226"
POLICE = "Segoe UI"


# ---------- Module temporaire, utilisé tant que simulation.py est absent ----------
class SimulationTemporaire:
    """Données fictives en mémoire : aucun vrai fichier n'est touché."""

    def __init__(self):
        noms = ("document.txt", "photo.txt", "archive.txt")
        self.fichiers = {nom: "Disponible" for nom in noms}
        self.journal = []

    def _changer(self, etat, action):
        for nom in self.fichiers:
            self.fichiers[nom] = etat
            self.journal.append({
                "date": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
                "action": action,
                "fichier": nom,
                "resultat": etat
            })

    def simuler_incident(self):
        self._changer("Bloqué", "Incident simulé")

    def restaurer_fichiers(self):
        self._changer("Disponible", "Restauration")

    def obtenir_etat(self):
        return {
            "profil": {
                "identifiants": 5,
                "cookies": 12,
                "historique": 20
            },
            "fichiers": list(self.fichiers.items()),
            "journal": list(self.journal)
        }


def charger_simulation():
    """Retourne le module de simulation et un message."""

    try:
        import simulation
    except ModuleNotFoundError as erreur:
        if erreur.name != "simulation":
            raise
        return SimulationTemporaire(), "Mode temporaire : simulation.py absent"

    attendues = (
        "simuler_incident",
        "restaurer_fichiers",
        "obtenir_etat"
    )

    manquantes = [
        nom for nom in attendues
        if not hasattr(simulation, nom)
    ]

    if manquantes:
        return (
            SimulationTemporaire(),
            "Mode temporaire, manque : " + ", ".join(manquantes)
        )

    return simulation, "Module simulation.py connecté"


# ---------- Widgets et dessins ----------
class Bouton(tk.Canvas):
    """Bouton à coins arrondis avec effet au survol."""

    def __init__(
        self, parent, texte, commande, couleur,
        texte_couleur="white", largeur=82, hauteur=48, taille=16
    ):
        super().__init__(
            parent,
            width=largeur,
            height=hauteur,
            bg=parent["bg"],
            highlightthickness=0,
            cursor="hand2"
        )

        r, w, h = 16, largeur - 2, hauteur - 2

        points = (
            r, 2, r, 2, w-r, 2, w-r, 2, w, 2,
            w, r, w, r, w, h-r, w, h-r, w, h,
            w-r, h, w-r, h, r, h, r, h, 2, h,
            2, h-r, 2, h-r, 2, r, 2, r, 2, 2
        )

        forme = self.create_polygon(
            points, smooth=True, fill=couleur, outline=OR
        )

        self.create_text(
            largeur / 2,
            hauteur / 2,
            text=texte,
            fill=texte_couleur,
            font=(POLICE, taille, "bold")
        )

        self.bind(
            "<Enter>",
            lambda e: self.itemconfig(forme, width=3, outline="white")
        )
        self.bind(
            "<Leave>",
            lambda e: self.itemconfig(forme, width=1, outline=OR)
        )
        self.bind("<Button-1>", lambda e: commande())


def rond(c, x, y, r, couleur, contour=""):
    c.create_oval(
        x-r, y-r, x+r, y+r,
        fill=couleur, outline=contour
    )


def bonhomme(c, x, y):
    rond(c, x, y+22, 18, "white")
    rond(c, x, y-3, 13, "white")
    rond(c, x, y-23, 10, "white")

    c.create_rectangle(
        x-8, y-44, x+8, y-31,
        fill="#222", outline=OR
    )
    c.create_line(
        x-12, y-31, x+12, y-31,
        fill="#222", width=4
    )

    for dx in (-4, 4):
        rond(c, x+dx, y-26, 1.5, "black")

    c.create_polygon(
        x, y-23, x+13, y-20, x, y-19,
        fill="orange"
    )
    c.create_line(
        x-10, y-13, x+10, y-13,
        fill=ROUGE, width=5
    )
    c.create_line(
        x-12, y-5, x-30, y-17,
        fill=BRUN, width=3
    )
    c.create_line(
        x+12, y-5, x+30, y-17,
        fill=BRUN, width=3
    )


def sapin(c, x, y):
    c.create_rectangle(
        x-6, y+60, x+6, y+70,
        fill=BRUN, outline=""
    )

    for haut, demi in ((0, 22), (17, 30), (34, 38)):
        c.create_polygon(
            x, y+haut,
            x-demi, y+haut+27,
            x+demi, y+haut+27,
            fill=VERT,
            outline=VERT_CLAIR
        )

    for dx, dy, coul in (
        (-6, 20, ROUGE),
        (8, 24, OR),
        (-16, 40, OR),
        (10, 43, ROUGE),
        (-24, 57, ROUGE),
        (2, 55, "#4DA6FF"),
        (24, 57, OR)
    ):
        rond(c, x+dx, y+dy, 4, coul)

    c.create_text(
        x, y, text="★",
        fill=OR, font=(POLICE, 14)
    )


def cadeau(c, x, y, taille, couleur):
    c.create_rectangle(
        x, y, x+taille, y+taille,
        fill=couleur, outline="white"
    )
    c.create_line(
        x+taille/2, y, x+taille/2, y+taille,
        fill=OR, width=4
    )
    c.create_line(
        x, y+taille/2, x+taille, y+taille/2,
        fill=OR, width=4
    )
    c.create_text(x+taille/2, y-5, text="🎀", fill=OR)


# ---------- Application ----------
class Application(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("CyberSafe – Christmas Calculator & Ransomware Simulation")
        self.geometry("1180x720")
        self.minsize(1100, 660)

        if self.tk.call("tk", "windowingsystem") == "win32":
            self.state("zoomed")

        self.configure(bg=SAPIN)

        self.calculatrice = Calculatrice()
        self.simulation, self.mode = charger_simulation()

        self._style()
        self._entete()
        self._pied()
        self._journal()

        milieu = tk.Frame(self, bg=SAPIN)
        milieu.pack(fill="both", expand=True, padx=12, pady=4)

        self._zone_calculatrice(milieu)
        self._zone_simulation(milieu)

        self.bind("<Key>", self._clavier)

        # Afficher les fichiers et le journal au démarrage,
        # mais ne pas afficher les compteurs du profil.
        self.actualiser_interface()

        self.profil.config(
            text="Profil fictif : en attente de simulation"
        )

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=CREME,
            fieldbackground=CREME,
            rowheight=24,
            font=(POLICE, 10)
        )

        style.configure(
            "Treeview.Heading",
            background=ROUGE,
            foreground="white",
            font=(POLICE, 10, "bold")
        )

    def _panneau(self, parent, titre):
        return tk.LabelFrame(
            parent,
            text=f" ❄ {titre} ❄ ",
            bg=PANNEAU,
            fg=OR,
            font=("Georgia", 12, "bold"),
            labelanchor="n",
            highlightthickness=2,
            highlightbackground=OR,
            bd=0,
            padx=10,
            pady=4
        )

    def _entete(self):
        c = tk.Canvas(
            self, height=88,
            bg=SAPIN, highlightthickness=0
        )
        c.pack(fill="x")

        def dessiner(evenement):
            c.delete("all")
            largeur = evenement.width

            for x in range(0, largeur, 80):
                c.create_line(
                    x, 4, x+40, 20, x+80, 4,
                    smooth=True, fill=VERT_CLAIR, width=2
                )

            for i, x in enumerate(range(20, largeur, 40)):
                rond(
                    c, x, 17, 5,
                    (ROUGE, OR, "#4DA6FF", "white")[i % 4]
                )

            for x in range(40, largeur-110, 90):
                c.create_text(
                    x, random.randint(32, 80),
                    text=random.choice("❄★"),
                    fill=random.choice((OR, "white")),
                    font=(POLICE, 10)
                )

            c.create_rectangle(
                largeur/2-280, 30,
                largeur/2+280, 80,
                fill=ROUGE, outline=OR, width=2
            )

            c.create_text(
                largeur/2, 55,
                text="🎄 CyberSafe – Simulation pédagogique 🎄",
                fill=CREME,
                font=("Georgia", 18, "bold")
            )

            bonhomme(c, largeur-55, 48)

        c.bind("<Configure>", dessiner)

    def _zone_calculatrice(self, parent):
        zone = self._panneau(parent, "Christmas Calculator")
        zone.pack(side="left", fill="y", padx=(0, 10))

        chapeau = tk.Canvas(
            zone, width=70, height=30,
            bg=PANNEAU, highlightthickness=0
        )
        chapeau.pack()

        chapeau.create_polygon(
            12, 24, 34, 1, 56, 14, 48, 24,
            fill=ROUGE
        )
        chapeau.create_rectangle(
            8, 22, 52, 29,
            fill="white", outline=""
        )
        rond(chapeau, 57, 15, 5, "white")

        self.ecran = tk.Label(
            zone,
            bg=CREME,
            fg=SAPIN,
            anchor="e",
            width=1,
            font=("Consolas", 22, "bold"),
            padx=8,
            pady=4,
            highlightthickness=2,
            highlightbackground=OR
        )
        self.ecran.pack(fill="x", pady=(2, 4))

        grille = tk.Frame(zone, bg=PANNEAU)
        grille.pack()

        rangees = (
            ("C", "DEL", "%", "÷"),
            ("7", "8", "9", "×"),
            ("4", "5", "6", "−"),
            ("1", "2", "3", "+"),
            ("0", ".", "=")
        )

        for ligne, rangee in enumerate(rangees):
            for colonne, touche in enumerate(rangee):
                couleur, texte = ROUGE, "white"

                if touche.isdigit() or touche == ".":
                    couleur, texte = CREME, SAPIN
                elif touche == "=":
                    couleur, texte = OR, SAPIN

                double = touche == "="

                Bouton(
                    grille,
                    touche,
                    lambda t=touche: self.appuyer(t),
                    couleur,
                    texte,
                    largeur=170 if double else 82,
                    hauteur=44
                ).grid(
                    row=ligne,
                    column=colonne,
                    columnspan=2 if double else 1,
                    padx=3,
                    pady=2
                )

    def _zone_simulation(self, parent):
        zone = self._panneau(
            parent, "Simulation pédagogique (fictive)"
        )
        zone.pack(side="left", fill="both", expand=True)

        actions = tk.Frame(zone, bg=PANNEAU)
        actions.pack(pady=4)

        Bouton(
            actions,
            "Simuler l'incident",
            self.simuler_incident,
            ROUGE,
            largeur=220,
            taille=12
        ).pack(side="left", padx=8)

        Bouton(
            actions,
            "Restaurer les fichiers",
            self.restaurer_fichiers,
            VERT,
            largeur=220,
            taille=12
        ).pack(side="left", padx=8)

        tk.Label(
            zone,
            text=self.mode,
            bg=PANNEAU,
            fg=VERT_CLAIR
        ).pack()

        self.profil = tk.Label(
            zone,
            bg=CREME,
            fg=SAPIN,
            font=(POLICE, 10, "bold"),
            pady=6
        )
        self.profil.pack(fill="x", pady=4)

        self.fichiers = ttk.Treeview(
            zone,
            columns=("nom", "etat"),
            show="headings",
            height=4
        )

        self.fichiers.heading("nom", text="Nom du fichier")
        self.fichiers.heading("etat", text="État du fichier")

        self.fichiers.tag_configure(
            "Disponible",
            background=VERT_CLAIR,
            foreground="#0F5C2E"
        )

        self.fichiers.tag_configure(
            "Bloqué",
            background=ROUGE_CLAIR,
            foreground=ROUGE
        )

        self.fichiers.pack(fill="both", expand=True)

        compteurs = tk.Frame(zone, bg=PANNEAU)
        compteurs.pack(pady=4)

        self.disponibles = tk.Label(
            compteurs,
            bg=VERT_CLAIR,
            fg=SAPIN,
            width=24,
            pady=4,
            font=(POLICE, 11, "bold")
        )

        self.bloques = tk.Label(
            compteurs,
            bg=ROUGE_CLAIR,
            fg=ROUGE,
            width=24,
            pady=4,
            font=(POLICE, 11, "bold")
        )

        self.disponibles.pack(side="left", padx=8)
        self.bloques.pack(side="left", padx=8)

    def _journal(self):
        zone = self._panneau(self, "Journal des événements")
        zone.pack(side="bottom", fill="x", padx=12)

        colonnes = ("date", "action", "fichier", "resultat")

        self.journal = ttk.Treeview(
            zone,
            columns=colonnes,
            show="headings",
            height=3
        )

        for nom, titre in zip(
            colonnes,
            ("Date et heure", "Action", "Fichier", "Résultat")
        ):
            self.journal.heading(nom, text=titre)
            self.journal.column(nom, width=200)

        barre = ttk.Scrollbar(
            zone,
            command=self.journal.yview
        )

        self.journal.configure(yscrollcommand=barre.set)
        barre.pack(side="right", fill="y")
        self.journal.pack(fill="x")

    def _pied(self):
        c = tk.Canvas(
            self, height=82,
            bg=SAPIN, highlightthickness=0
        )
        c.pack(side="bottom", fill="x")

        def dessiner(evenement):
            c.delete("all")
            largeur = evenement.width

            for x in range(-20, largeur, 70):
                c.create_oval(
                    x, 66, x+110, 110,
                    fill="white", outline=""
                )

            sapin(c, 55, 4)
            cadeau(c, 100, 48, 26, ROUGE)
            cadeau(c, 132, 56, 18, VERT)
            cadeau(c, largeur-60, 46, 28, ROUGE)
            cadeau(c, largeur-95, 54, 20, "#2F6FB0")

            for x in range(200, largeur-120, 65):
                c.create_text(
                    x, random.randint(12, 50),
                    text=random.choice("❄❅★"),
                    fill=random.choice(("white", OR)),
                    font=(POLICE, 12)
                )

        c.bind("<Configure>", dessiner)

    # ---------- Calculatrice ----------
    def appuyer(self, touche):
        texte = self.calculatrice.appuyer(touche)
        taille = 22 if len(texte) <= 18 else 11
        self.ecran.config(
            text=texte,
            font=("Consolas", taille, "bold")
        )

    def _clavier(self, evenement):
        speciales = {
            "Return": "=",
            "KP_Enter": "=",
            "BackSpace": "DEL",
            "Escape": "C"
        }

        symboles = {
            "*": "×",
            "/": "÷",
            "-": "−",
            ",": "."
        }

        touche = (
            speciales.get(evenement.keysym)
            or symboles.get(evenement.char, evenement.char)
        )

        if touche.upper() == "C":
            touche = "C"

        if touche in list("0123456789.+−×÷%=") + ["C", "DEL"]:
            self.appuyer(touche)

    # ---------- Simulation ----------
    def _executer(self, fonction):
        try:
            fonction()
            self.actualiser_interface()
            return True

        except Exception as erreur:
            messagebox.showerror(
                "Erreur de simulation",
                str(erreur)
            )
            return False

    def simuler_incident(self):
        # La lecture du profil et le blocage sont déclenchés ici.
        if self._executer(self.simulation.simuler_incident):
            self.actualiser_profil()

    def restaurer_fichiers(self):
        self._executer(self.simulation.restaurer_fichiers)

    def actualiser_profil(self):
        """Affiche les compteurs du profil après la simulation."""

        profil = self.simulation.obtenir_etat()["profil"]

        self.profil.config(
            text="Profil fictif du navigateur   |   "
            f"Identifiants : {profil['identifiants']}   •   "
            f"Cookies : {profil['cookies']}   •   "
            f"Historique : {profil['historique']}"
        )

    def actualiser_interface(self):
        """Actualise les fichiers, les statistiques et le journal."""

        try:
            etat = self.simulation.obtenir_etat()

            self.actualiser_fichiers(etat["fichiers"])
            self.actualiser_statistiques(etat["fichiers"])
            self.actualiser_journal(etat["journal"])

        except (KeyError, TypeError, ValueError) as erreur:
            messagebox.showerror(
                "Format inattendu",
                f"Données de simulation : {erreur}"
            )

    def actualiser_fichiers(self, fichiers):
        self.fichiers.delete(*self.fichiers.get_children())

        for nom, etat in fichiers:
            self.fichiers.insert(
                "",
                "end",
                values=(nom, etat),
                tags=(etat,)
            )

    def actualiser_statistiques(self, fichiers):
        bloques = sum(
            1 for _, etat in fichiers
            if etat == "Bloqué"
        )

        self.disponibles.config(
            text=f"Fichiers disponibles : {len(fichiers) - bloques}"
        )

        self.bloques.config(
            text=f"Fichiers bloqués : {bloques}"
        )

    def actualiser_journal(self, evenements):
        self.journal.delete(*self.journal.get_children())

        for e in evenements:
            ligne = self.journal.insert(
                "",
                "end",
                values=(
                    e["date"],
                    e["action"],
                    e.get("fichier") or "—",
                    e["resultat"]
                )
            )

            self.journal.see(ligne)
