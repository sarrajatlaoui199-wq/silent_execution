
# file_registry.py

# Registre de fichiers entièrement fictifs
files = [
    {
        "id": "F001",
        "name": "document_demo.pdf",
        "status": "disponible"
    },
    {
        "id": "F002",
        "name": "photo_demo.jpg",
        "status": "disponible"
    },
    {
        "id": "F003",
        "name": "notes_demo.txt",
        "status": "disponible"
    },
    {
        "id": "F004",
        "name": "rapport_demo.docx",
        "status": "disponible"
    }
]


def display_files():
    """Affiche les fichiers fictifs et leurs états."""

    print("\n========== REGISTRE DES FICHIERS ==========")

    for file in files:
        print(
            f"{file['id']} | "
            f"{file['name']} | "
            f"{file['status']}"
        )


def get_counters():
    """Calcule les compteurs des fichiers."""

    available = sum(
        1 for file in files
        if file["status"] == "disponible"
    )

    blocked = sum(
        1 for file in files
        if file["status"] == "bloqué"
    )

    return {
        "available": available,
        "blocked": blocked,
        "total": len(files)
    }


def display_counters():
    """Affiche les compteurs."""

    counters = get_counters()

    print("\n========== COMPTEURS ==========")
    print("Total :", counters["total"])
    print("Disponibles :", counters["available"])
    print("Bloqués :", counters["blocked"])


if __name__ == "__main__":
    display_files()
    display_counters()
