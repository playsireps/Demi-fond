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
