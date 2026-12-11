# Rapport de tests · 8.9.2-alpha (11 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

- `t141.py` · taille des tuiles (6, 12, 20 et 30 élèves ; 1024 × 768, 390 × 844, 1366 × 1024 ; mode normal et mode Animer, soit 24 cas) : aucun élément ne dépasse de sa tuile, le prénom est toujours visible. En mode Animer sur 1024 × 768 : 6 élèves → grandes tuiles (2 colonnes), 12 → moyennes (3), 20 → compactes (4), 30 → compactes (5), toute la classe visible sans défiler. Sur téléphone, à partir de 20 élèves, la page défile.
- `t141.py` · résultats (20 élèves, 6 signaux passés ; un élève : avance au 1er, deux retards au 4e, arrêt au 5e) :
  - en tête : 96 % de balises réussies (115 sur 120), 2 avances, 2 retards, 2 arrêts ;
  - ligne de l'élève : ⏩ ✓ ✓ ⏪2 🛑 ✓ → 3 / 6, 1 avance, 2 retards, 1 arrêt, −4,5 de pénalités ;
  - export : « avance ; réussie ; réussie ; retard ×2 ; arrêt ; réussie ; 3 ; 6 ; 1 ; 2 ; 1 » ;
  - Toutes les courses : « ✅ 6/6 ⏩ 0 · ⏪ 0 · 🛑 0 » ; Données des élèves : « balises ✅ 3/6 ⏩ 1 · ⏪ 2 · 🛑 1 » ;
  - 0 erreur JS.
- `t141d.py` : course de balise avec seulement un retard saisi → « Course ajoutée à l'historique ».
- `fr141.py` : synthèse de balise et tuiles en anglais sur la tablette élève : plus aucun texte français.
- Non-régression : `smoke.py` 82 écrans × 4 formats, 0 problème ; `t84c`, `t90b` à `t94b`, `t104` (aucun doublon), `t108`, `t120c`, `t122d`, `t124c`, `t130c`, `t132`, `t133`, `t135`, `t140` : 0 erreur JS.
- `t892sw.py` : mise à jour 8.6.0 → 8.9.2, cache unique v892a, données conservées, hors connexion OK.
