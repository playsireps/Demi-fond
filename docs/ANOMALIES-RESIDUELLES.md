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
| 12 | Régularité : temps de passage disponibles (8.3) ; indicateurs (écart-type, coefficient de variation…) et graphiques à venir | Attendu | PED-03 |
| 17 | Temps de passage saisis sur une tablette élève non transmis à l'enseignant (le QR des saisies ne porte que les compteurs) | Moyenne | PED-06 |
| 18 | En mode Expert, sur des tuiles petites (nombreux coureurs, écran paysage), le texte est dense | Faible | Utiliser Intermédiaire ou la vue Liste ; UX-05 |
| 19 | Rattrapage et double appui sont distingués par l'allure (≤ 1,35 × allure de référence) : un élève qui change brutalement d'allure peut être mal classé | Faible | Le tableau signale le cas ; l'enseignant corrige |
| 20 | Volume : chaque appui allonge le journal (≈ 70 octets) et la sauvegarde ; une sauvegarde impossible (stockage plein) n'est pas signalée (comportement existant) | Moyenne | À surveiller sur iPad ; alerte de stockage à prévoir |
| 21 | Incertitude du chronométrage manuel (environ ± 0,3 s par appui) indiquée, mais non intégrée aux calculs | Info | PED-03 |
| 13 | Attendus en % de VMA uniquement (pas encore en distance, plots, tours ou temps) ; objectifs de stratégie et de régularité en texte libre | Moyenne | Extension possible après retour d'usage |
| 14 | Attendus par course et par classe ; pas de niveau « séquence » ou « leçon » distinct (copie vers les autres courses à la place) | Faible | À discuter |
| 15 | Projets saisis sur tablette élève : seuls ceux du jour sont lus (stratégie `st` / `st2`) | Faible | Conforme au fonctionnement existant |
| 16 | Tolérance par défaut 2,5 points de % VMA : valeur de départ, réglable, pas un seuil de réussite | Info | — |
