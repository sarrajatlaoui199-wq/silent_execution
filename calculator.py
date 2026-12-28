"""Logique de la calculatrice (aucun code graphique ici, aucun eval)."""
import re
from decimal import Decimal, DecimalException

OPERATEURS = "+−×÷"
LONGUEUR_MAX = 40


def calculer(expression):
    """Calcule une expression. Lève ValueError ou ZeroDivisionError."""
    jetons = re.findall(r"\d+\.?\d*|\.\d+|[+−×÷%]", expression)
    if not jetons or "".join(jetons) != expression:
        raise ValueError("expression invalide")
    position = 0

    def voir():
        return jetons[position] if position < len(jetons) else None

    def avancer():
        nonlocal position
        jeton = voir()
        position += 1
        return jeton

    def facteur():  # un nombre, avec signe − et % éventuels
        jeton = avancer()
        if jeton == "−":
            return -facteur()
        if jeton is None or jeton in OPERATEURS + "%":
            raise ValueError("expression invalide")
        valeur = Decimal(jeton)
        while voir() == "%":
            avancer()
            valeur /= 100
        return valeur

    def terme():  # × et ÷ sont prioritaires
        valeur = facteur()
        while voir() in ("×", "÷"):
            operateur = avancer()
            droite = facteur()
            if operateur == "×":
                valeur *= droite
            elif droite == 0:
                raise ZeroDivisionError
            else:
                valeur /= droite
        return valeur

    total = terme()
    while voir() in ("+", "−"):
        if avancer() == "+":
            total += terme()
        else:
            total -= terme()
    if position != len(jetons):
        raise ValueError("expression invalide")
    return total


def formater(valeur):
    if abs(valeur) >= Decimal("1e15"):
        raise ValueError("nombre trop grand")
    texte = format(valeur.quantize(Decimal("1e-10")), "f")
    texte = texte.rstrip("0").rstrip(".")
    if texte in ("-0", ""):
        texte = "0"
    return texte.replace("-", "−")


class Calculatrice:
    """Garde l'expression en cours et réagit aux boutons."""

    def __init__(self):
        self.effacer()

    def effacer(self):
        self.expression = ""
        self.erreur = ""
        self.resultat = False  # True juste après « = »

    def affichage(self):
        return self.erreur or self.expression or "0"

    def appuyer(self, touche):
        if touche == "C":
            self.effacer()
        elif touche == "DEL":
            if self.erreur:
                self.effacer()
            else:
                self.expression = self.expression[:-1]
                self.resultat = False
        elif touche == "=":
            self._egal()
        elif len(self.expression) >= LONGUEUR_MAX and not self.resultat:
            return self.affichage()
        elif touche.isdigit() or touche == ".":
            self._chiffre(touche)
        elif touche in OPERATEURS:
            self._operateur(touche)
        elif touche == "%":
            if self.expression and self.expression[-1] in "0123456789.":
                self.expression += "%"
                self.resultat = False
        return self.affichage()

    def _chiffre(self, touche):
        if self.erreur or self.resultat:
            self.effacer()
        if self.expression.endswith("%"):
            return  # il faut d'abord choisir une opération
        nombre = re.split(r"[+−×÷]", self.expression)[-1]
        if touche == ".":
            if "." not in nombre:
                self.expression += "." if nombre else "0."
        elif nombre == "0":
            self.expression = self.expression[:-1] + touche
        else:
            self.expression += touche

    def _operateur(self, touche):
        if self.erreur:
            self.effacer()
        self.resultat = False
        texte = self.expression.rstrip(".")
        if touche == "−" and (not texte or texte[-1] in "×÷"):
            self.expression = texte + touche  # nombre négatif
            return
        texte = texte.rstrip(OPERATEURS)
        self.expression = texte + touche if texte else ""

    def _egal(self):
        if self.erreur or not self.expression:
            return
        try:
            self.expression = formater(calculer(self.expression))
            self.resultat = True
        except ZeroDivisionError:
            self.effacer()
            self.erreur = "Erreur : division par zéro"
        except (ValueError, DecimalException) as probleme:
            self.effacer()
            self.erreur = f"Erreur : {probleme}" if isinstance(probleme, ValueError) else "Erreur de calcul"
