# Rapport de tests · 8.7.5-alpha (9 décembre 2026)

Chrome (Playwright), données fictives.

- `t118.py` (élève VMA 13,5 km/h, séries de 3 min, plots tous les 50 m) : 14 plots saisis → 104 % de VMA (700 m en 3 min = 14 km/h) ; 90 % saisi → 12 plots ; case vidée → retour à la valeur automatique (11,5 plots, 85 %) ; course de 800 m : 3:20 saisi → 107 %.
- Suivi individualisé à l'intérieur de la partie « Attendus de l'enseignant », avant « Projet choisi par l'élève ».
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème ; `t84c.py` identique à la 8.7.4 ; `t90` à `t96`, `t104`, `t108`, `t110`, `t112`, `t113`, `t116` : 0 erreur JS ; `enover.py` : aucun débordement.
- `t875sw.py` : mise à jour 8.6.0 → 8.7.5, cache unique v875a, données conservées, hors connexion OK.
