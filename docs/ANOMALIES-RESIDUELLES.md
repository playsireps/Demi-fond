# Anomalies et limites résiduelles · 8.1.0-alpha

| # | Anomalie ou limite | Gravité | Statut |
|---|---|---|---|
| 1 | Compatibilité iPad mini 2 / iOS 12 non validée sur appareil réel (pas de WebKit ici) | Élevée tant que non testée | À tester sur l'appareil |
| 2 | Le symbole ◐ du bouton contraste s'affiche « ‹ » dans la barre du haut (police) | Faible | Existant avant 8.1 ; retiré du bouton des Paramètres |
| 3 | Sur téléphone, le cockpit est long avant d'atteindre les univers | Faible | À revoir en UX-05 |
| 4 | « J'évalue · Compétences » compte 7 onglets | Faible | À revoir en UX-05 |
| 5 | La réception des QR élèves n'est pas tracée : le cockpit ne peut pas dire quelles tablettes ont été récupérées | Moyenne | Proposé en PED-06 |
| 6 | La vue `evaluation` redirige toujours vers `piliers` (double chemin technique) | Faible | Gardée volontairement, invisible pour l'utilisateur |
| 7 | Le contrôle C4 de `t80.py` donne le même résultat en 8.0.2 et 8.1 ; il suppose un réglage d'évaluation désactivé par défaut | Faible | Test à revoir |
| 8 | Les leçons à plusieurs courses archivées avec la 8.0.0 gardent les compteurs de la course 1 | Moyenne | Historique non recalculé (consigne) ; réarchiver si possible |
| 9 | Correctif R01 différent de celui de la branche RunNEPS (`withCourseObject`) | Moyenne | À aligner à réception des archives |
| 10 | Les illustrations mélangent style semi-réaliste et style BD | Faible | UX-05 |
| 11 | Tableau de pilotage plus large qu'un iPad en portrait (768 px) : défilement horizontal | Faible | Comme les autres grands tableaux ; à revoir en UX-05 |
| 12 | Régularité : indicateurs et graphiques disponibles (8.4) ; pas encore dans les fiches PDF ni dans l'espace élève (« Après ») | Moyenne | Exports (phase 4) et PED-06 |
| 22 | Classification des stratégies sur la droite d'ajustement des vitesses : une course très courte (2 ou 3 segments) donne un résultat fragile | Faible | Le nombre de segments est toujours affiché |
| 23 | Historique : stratégie et CV archivés, mais pas encore de graphique pour une séance archivée | Faible | À venir (bilans multi-séances) |
| 17 | Temps de passage saisis sur une tablette élève non transmis à l'enseignant (le QR des saisies ne porte que les compteurs) | Moyenne | PED-06 |
| 18 | En mode Expert, sur des tuiles petites (nombreux coureurs, écran paysage), le texte est dense | Faible | Utiliser Intermédiaire ou la vue Liste ; UX-05 |
| 19 | Rattrapage et double appui sont distingués par l'allure (≤ 1,35 × allure de référence) : un élève qui change brutalement d'allure peut être mal classé | Faible | Le tableau signale le cas ; l'enseignant corrige |
| 20 | Volume : chaque appui allonge le journal (≈ 70 octets) et la sauvegarde ; une sauvegarde impossible (stockage plein) n'est pas signalée (comportement existant) | Moyenne | À surveiller sur iPad ; alerte de stockage à prévoir |
| 21 | Incertitude du chronométrage manuel (environ ± 0,3 s par appui) indiquée, mais non intégrée aux calculs | Info | PED-03 |
| 13 | Attendus en % de VMA uniquement (pas encore en distance, plots, tours ou temps) ; objectifs de stratégie et de régularité en texte libre | Moyenne | Extension possible après retour d'usage |
| 14 | Attendus par course et par classe ; pas de niveau « séquence » ou « leçon » distinct (copie vers les autres courses à la place) | Faible | À discuter |
| 15 | Projets saisis sur tablette élève : seuls ceux du jour sont lus (stratégie `st` / `st2`) | Faible | Conforme au fonctionnement existant |
| 16 | Tolérance par défaut 2,5 points de % VMA : valeur de départ, réglable, pas un seuil de réussite | Info | — |

| 24 | 8.5 · Visionneuse PDF : sur iPad (Safari iOS 12), un PDF dans un cadre peut n'afficher que la première page. « Enregistrer » ouvre ou télécharge le fichier complet. | Moyenne | À vérifier sur l'iPad mini 2 |
| 25 | 8.5 · Fenêtre de séance : elle dépend de l'horloge de la tablette élève. Une date mal réglée ouvre ou ferme les chapitres à tort. | Faible | Vérifier la date des tablettes |
| 26 | 8.5 · La présence (absent, inapte) est mémorisée jusqu'à ce qu'on la change ; elle n'est pas remise à zéro chaque jour (date du statut gardée en interne) | Faible | « Tout le monde présent » en début de leçon ; remise à zéro automatique à discuter |
| 27 | 8.5 · Les courses au temps sans signal de balise n'affichent plus ⏩ ⏪. Les pénalités de balise déjà saisies restent comptées. | Faible | Voulu (type balise séparé) |
| 28 | 8.5 · L'échauffement et la présence ne figurent pas encore dans les fiches PDF | Faible | À venir |
| 29 | 8.5 · L'élève inapte n'apparaît que dans le carnet ; le parcours « En EPS » (Avant/Pendant/Après) reste réservé aux coureurs | Faible | À discuter |
