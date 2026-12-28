"""Deux scénarios de données fictives pour les essais du projet P4."""

SCENARIO_1_PROFIL_COMPLET = {
    "profile": {"id": "PROFILE-001", "name": "Sarra"},
    "credentials": [
        {"id": "CRED-001", "site": "bibliotheque-demo.test"},
        {"id": "CRED-002", "site": "cours-demo.test"},
    ],
    "cookies": [
        {"id": "COOKIE-001", "name": "session_demo"},
        {"id": "COOKIE-002", "name": "theme_demo"},
        {"id": "COOKIE-003", "name": "language_demo"},
    ],
    "history": [
        {"id": "HIST-001", "site": "bibliotheque-demo.test"},
        {"id": "HIST-002", "site": "cours-demo.test"},
        {"id": "HIST-003", "site": "actualites-demo.test"},
    ],
}

# Scénario inédit : la catégorie cookies est volontairement absente.
SCENARIO_2_SANS_COOKIES = {
    "profile": {"id": "PROFILE-002", "name": "Profil de test"},
    "credentials": [{"id": "CRED-101", "site": "portail-demo.test"}],
    "history": [
        {"id": "HIST-101", "site": "documentation-demo.test"},
        {"id": "HIST-102", "site": "actualites-demo.test"},
    ],
}
