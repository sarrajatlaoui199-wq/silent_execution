# event_log.py
from datetime import datetime

events = []
journal = events  # Alias : simulation.py et interface.py lisent la même liste.


def record_event(action, fictional_id, result):
    """Enregistre un événement horodaté en mémoire."""
    event = {
        "time": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "action": action,
        "fictional_id": fictional_id,
        "result": result,
    }
    events.append(event)
    return event


def display_log():
    """Affiche les événements dans leur ordre d'enregistrement."""
    print("\n========== JOURNAL DES ÉVÉNEMENTS ==========")
    if not events:
        print("Aucun événement enregistré.")
        return
    for event in events:
        print(
            f"[{event['time']}] Action : {event['action']} | "
            f"ID : {event['fictional_id']} | Résultat : {event['result']}"
        )


if __name__ == "__main__":
    record_event("Lecture du profil", "PROFILE-001", "8 entrées traitées")
    record_event("Tentative de blocage", "F01", "Changement d'état effectué")
    record_event("Tentative de blocage", "F01", "Aucun changement : déjà bloqué")
    record_event("Restauration", "F01", "État initial rétabli")
    display_log()
