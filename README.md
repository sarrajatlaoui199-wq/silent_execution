# silent_execution
Silent Execution
1. Présentation
Silent Execution est un mini-projet pédagogique réalisé en Python.
Il propose une simulation contrôlée du fonctionnement d'un rançongiciel,
afin de comprendre ses effets sur des données fictives et d'observer les
mécanismes de journalisation et de restauration.
Important : le projet est entièrement fictif. Il ne chiffre, ne
bloque et ne modifie aucun vrai fichier de l'ordinateur. Les fichiers
simulés sont conservés en mémoire pendant l'exécution du programme.

2. Objectifs
- Présenter une calculatrice Python intégrée à l'application.
- Afficher un profil de navigateur contenant des données inventées.
- Simuler le blocage de fichiers fictifs.
- Empêcher qu'un même fichier soit comptabilisé comme bloqué plusieurs
  fois.
- Restaurer les fichiers simulés.
- Enregistrer les actions dans un journal horodaté.
3. Fonctionnalités
Calculatrice
Effectue les opérations arithmétiques proposées par l'interface.
Profil fictif du navigateur
Affiche des nombres d'identifiants, de cookies et d'éléments
d'historique fictifs. Ces données sont utilisées uniquement pour la
démonstration.
Simulation de l'incident
Lorsque l'utilisateur clique sur « Simuler l'incident » : 1. Le
profil fictif est lu. 2. Les compteurs des fichiers sont affichés avant
l'incident. 3. Les fichiers encore disponibles passent à l'état «
bloqué ». 4. Les compteurs et la liste des fichiers sont actualisés.
5. Les actions sont ajoutées au journal.

Un fichier déjà bloqué n'est pas bloqué une deuxième fois.
Restauration
Lorsque l'utilisateur clique sur « Restaurer les fichiers », les
fichiers bloqués repassent à l'état « disponible ». La restauration
est également enregistrée dans le journal.
Journal d'événements
Le journal conserve, pendant l'exécution, la date et l'heure, l'action
effectuée, l'identifiant fictif concerné et le résultat.
4. Organisation du projet
Les fichiers Python sont organisés autour des responsabilités suivantes
:
  Fichier                             Rôle
  main.py                           Point d'entrée de l'application

  interface.py                      Interface graphique et interactions
utilisateur

  calculatrice.py                   Fonctionnalités de la calculatrice

  simulation.py                     Coordination de la simulation et de
la restauration

  browser_profile.py                Données et lecture du profil fictif

  file_registry.py                  Registre des fichiers fictifs et
compteurs
event_log.py                      Enregistrement et affichage du
journal
Les noms ci-dessus correspondent à l'organisation prévue du projet. Si
votre dossier utilise un nom différent pour le fichier de la
calculatrice ou le point d'entrée, conservez le nom réellement présent
dans votre projet.
5. Prérequis
- Python 3 installé.
- Tkinter, généralement inclus avec l'installation standard de Python.
- Un éditeur ou environnement Python, par exemple Thonny.
Aucune connexion Internet n'est nécessaire pour exécuter la simulation.
6. Installation et lancement
1. Décompresser le dossier du projet, si nécessaire.
2. Ouvrir le dossier dans Thonny ou dans un autre éditeur Python.
3. Vérifier que les fichiers Python du projet se trouvent dans le même
   dossier, sauf si votre organisation utilise des sous-dossiers et des
   imports adaptés.
4. Ouvrir main.py.
5. Exécuter le programme.
Ne lancez pas simulation.py directement : lancez le point d'entrée
de l'application (main.py) afin d'utiliser l'interface graphique.
7. Scénarios de test manuel
  Test                    Action                  Résultat attendu
  Démarrage               Lancer main.py        L'interface s'ouvre ;
aucune simulation n'est
déclenchée
automatiquement.

  Connexion du module     Vérifier le statut      Le message indique que
affiché                 le module
simulation.py est
connecté.

  Incident                Cliquer sur « Simuler   Les fichiers
l'incident »            disponibles passent à
l'état « bloqué ».

  Double blocage          Cliquer une deuxième    Un fichier déjà bloqué
fois sur « Simuler      n'est pas comptabilisé
l'incident »            une deuxième fois.

  Restauration            Cliquer sur « Restaurer Les fichiers bloqués
les fichiers »          repassent à l'état «
disponible ».
Journal                 Consulter le journal    Les actions et leurs
résultats sont affichés
avec leur date et
heure.
8. Sécurité et limites
- Toutes les données du navigateur sont inventées.
- Les fichiers simulés sont des objets en mémoire, pas des fichiers
  réels du disque.
- Le programme ne réalise aucun chiffrement réel.
- Le programme ne collecte aucune information personnelle.
- Les données de simulation sont temporaires et ne constituent pas un
  système de sauvegarde.
9. Conclusion
Silent Execution illustre, dans un environnement local et sans
danger, le déroulement d'un incident fictif, le suivi des actions dans
un journal et la restauration des éléments simulés. Le projet a un
objectif exclusivement pédagogique.
