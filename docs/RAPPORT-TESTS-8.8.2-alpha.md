# Rapport de tests · 8.8.2-alpha (10 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

- `t122.py` :
  - Correspondance VMA → chasuble vérifiée de 7 à 21 km/h (7, 8, 8,5 → blanc ; 9 → rouge ; 10,5 → bleu ciel ; 11 → jaune fluo ; 12 → vert clair ; 13,5 → bleu ; 14 → noir ; 15 → vert foncé ; 16,5 → jaune foncé ; 17 → orange ; 18 → rose ; 19,5 et 21 → violet).
  - « Former les groupes » en mode chasubles : Léo 13,5 → Bleu, Sarah 11 → Jaune fluo, Hugo 14,5 → Noir…
  - Pastille de l'équipe Bleu → palette de 12 couleurs → Violet : les 4 élèves passent en Violet ; équipe « Les Gazelles » → orange, nom conservé.
  - Tableau : attendus de la leçon « C1 85 % C3 98 % » ; projet 90 % pour une VMA de 11 → « ≈ 10 plots par série » (3 min), « 800 m en 4:51 » (distance), « ≈ 165 m en 1 min (3½ plots), à chaque signal » (balise).
- `t123.py` (VMA 13,5 km/h, attendu 80-90 %) : tuile « 🎯 attendu 11-12 » (3 min, plots tous les 50 m), « 3:57-4:27 » (800 m), « 180-205 m » (balise, signal 60 s), en mode normal et en mode Animer ; sans attendu individuel, celui de la classe ou de la série s'affiche.
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème ; `t84c.py` identique à la 8.8.1 ; `t90` à `t96`, `t104`, `t108`, `t110`, `t112`, `t113`, `t116`, `t120`, `t121` : 0 erreur JS ; `enover.py` : aucun débordement.
- `t882sw.py` : mise à jour 8.6.0 → 8.8.2, cache unique v882a, données conservées, hors connexion OK.
