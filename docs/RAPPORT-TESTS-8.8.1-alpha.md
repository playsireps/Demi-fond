# Rapport de tests · 8.8.1-alpha (10 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

- `t121.py` :
  - Mes élèves : onglets Classes & élèves, Observation, Carnet ; groupes et équipes sous le tableau ; l'ancien lien « groupes » ouvre Classes & élèves au bon endroit.
  - Tableau : colonnes Attendu, Projet élève, Forme après la VMA. Attendu « 80-90 » → 80 à 90 % pour l'élève (prioritaire sur la série) ; projet 88 % → 88 % sur les 3 séries, « ≈ 12 plots par série » ; forme du jour → cible 78 % ; changement de course (800 m) depuis le tableau.
  - Contrats : projet pour toute la course affiché (88) ; 12 plots → 12 sur les 3 séries (109 %) ; « Série par série » → 3 lignes.
  - Élève, J'observe : bouton « J'anime » → chrono en mode Animer.
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème ; `t84c.py` identique à la 8.8.0 ; `t90` à `t96`, `t104` (aucun doublon), `t108`, `t110`, `t112`, `t113`, `t116`, `t120` : 0 erreur JS ; `enover.py` : aucun débordement.
- `t881sw.py` : mise à jour 8.6.0 → 8.8.1, cache unique v881a, données conservées, hors connexion OK.
