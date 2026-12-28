
"""Simulation pédagogique sur un profil et des fichiers entièrement fictifs."""

from browser_profile import browser_data, read_browser_profile
from file_registry import files, display_files, get_counters
from event_log import record_event, display_log, events


def show_counters(title):
    counters = get_counters()
    print(f"\n========== {title} ==========")
    print("Total :", counters["total"])
    print("Disponibles :", counters["available"])
    print("Bloqués :", counters["blocked"])


def _profil_compteurs():
    return {
        "identifiants": len(browser_data.get("credentials", [])),
        "cookies": len(browser_data.get("cookies", [])),
        "historique": len(browser_data.get("history", [])),
    }


def start_simulation():
    """Lit le profil puis tente de bloquer chaque fichier du registre."""

    print("\n========== DÉBUT DE LA SIMULATION ==========")

    # 1. Lecture du profil navigateur fictif
    print("\n--- Lecture du navigateur ---")
    total_entries = read_browser_profile(browser_data)

    record_event(
        "Lecture du profil",
        browser_data.get("profile", {}).get("id", "PROFILE-UNKNOWN"),
        f"{total_entries} entrées traitées",
    )

    # 2. Compteurs avant l'incident
    show_counters("AVANT L'INCIDENT")

    # 3. Blocage simulé des fichiers
    print("\n--- Blocage simulé des fichiers ---")

    for file in files:
        if file["status"] == "disponible":
            file["status"] = "bloqué"
            resultat = "Succès : changement d'état (Disponible -> Bloqué)"
            print(file["id"], ":", file["name"], "=> Bloqué")
        else:
            resultat = "Aucun changement : fichier déjà bloqué"
            print(file["id"], ":", file["name"], "=> Déjà bloqué")

        record_event("Tentative de blocage", file["id"], resultat)

    # 4. Compteurs après l'incident
    show_counters("APRÈS L'INCIDENT")

    display_files()
    display_log()


def restore_files():
    """Restaure les fichiers bloqués et journalise chaque tentative."""

    print("\n========== RESTAURATION ==========")

    for file in files:
        if file["status"] == "bloqué":
            file["status"] = "disponible"
            resultat = "Succès : changement d'état (Bloqué -> Disponible)"
            print(file["id"], ":", file["name"], "=> Restauré")
        else:
            resultat = "Aucun changement : fichier déjà disponible"
            print(file["id"], ":", file["name"], "=> Déjà disponible")

        record_event("Tentative de restauration", file["id"], resultat)

    show_counters("APRÈS RESTAURATION")

    display_files()
    display_log()


# Fonctions appelées par interface.py
def simuler_incident():
    start_simulation()


def restaurer_fichiers():
    restore_files()


def obtenir_etat():
    """Retourne les données au format attendu par l'interface Tkinter."""

    profil = _profil_compteurs()

    fichiers_interface = [
        (
            file["name"],
            "Bloqué" if file["status"] == "bloqué" else "Disponible"
        )
        for file in files
    ]

    journal_interface = [
        {
            "date": event["time"],
            "action": event["action"],
            "fichier": event["fictional_id"],
            "resultat": event["result"],
        }
        for event in events
    ]

    return {
        "profil": profil,
        "fichiers": fichiers_interface,
        "journal": journal_interface
    }
