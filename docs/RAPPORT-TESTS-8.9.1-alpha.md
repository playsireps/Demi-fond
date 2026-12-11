# Rapport de tests · 8.9.1-alpha (11 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

- `t140.py` (course 1 en passage de balise, 6 × 1 min, signal toutes les 60 s, attendu de la classe 85 %, projet de 90 % pour un élève) :
  - 1024 × 768, mode normal et mode Animer, et 390 × 844 : aucun élément ne dépasse de sa tuile ; le prénom est visible.
  - Tuile de l'élève avec projet : « Léo · 205 m · 🎯 projet · /60 s » ; sans projet : « Sarah · 155 m · 🎯 attendu · /60 s ».
  - Touches : en avance, en retard, marche, arrêt, changement de rythme, et rien d'autre.
  - 0 erreur JS.
- `t140b.py` (téléphone) : deux appuis sur ⏩ et un sur 🛑 → touche « ⏩2 », arrêt enregistré ; 0 erreur JS.
- `t120c.py` (t120 avec le compteur lu sur la touche ⏩) : 0 erreur JS.
- Non-régression : `smoke.py` 82 écrans × 4 formats, 0 problème ; `t84c`, `t90b` à `t94b`, `t121c`, `t122d`, `t123`, `t124c`, `t130c`, `t132`, `t133`, `t135` : 0 erreur JS. `t123` ne trouve plus l'ancienne mention « attendu » des tuiles de balise, remplacée par la distance (vérifiée par `t140`).
- `t891sw.py` : mise à jour 8.6.0 → 8.9.1, cache unique v891a, données conservées, hors connexion OK.
