
# browser_profile.py

# Profil fictif de DemoBrowser
browser_data = {
      "profile": {"id": "PROFILE-002", "name": "Profil de test"},
    "credentials": [{"id": "CRED-101", "site": "portail-demo.test"}],
    "history": [
        {"id": "HIST-101", "site": "documentation-demo.test"},
        {"id": "HIST-102", "site": "actualites-demo.test"},
    ],
}


def read_browser_profile(data):
    """Simule la lecture d'un profil navigateur fictif."""

    print("\n========== LECTURE DU PROFIL ==========")

    profile = data.get("profile", {})
    print("Profil :", profile.get("name", "Inconnu"))

    categories = ["credentials", "cookies", "history"]
    total = 0

    for category in categories:
        entries = data.get(category, [])

        # Vérifier que la catégorie contient une liste
        if not isinstance(entries, list):
            print(category, ": catégorie invalide")
            continue

        count = len(entries)
        total += count

        print(f"{category} : {count} entrées traitées")

    print("---------------------------------------")
    print("Total :", total, "entrées traitées")

    return total


if __name__ == "__main__":
    read_browser_profile(browser_data)
