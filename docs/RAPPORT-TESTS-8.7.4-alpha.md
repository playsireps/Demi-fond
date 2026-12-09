# Rapport de tests · 8.7.4-alpha (9 décembre 2026)

Chrome (Playwright), données fictives.

- `t117.py` : nouvelle séquence entièrement vide (aucun titre, contenu ni pilier) ; ancienne séquence proposée → 7 séances vidées, la séance datée par l'enseignant conservée ; « Vider la séquence » efface tout ; champ titre avec l'indication « Titre de la séance 1 ».
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème ; `t84c.py` identique à la 8.7.3 ; `t90` à `t96`, `t104`, `t108`, `t110`, `t112` (séquence : ajout, validation, ouverture dans la Leçon du jour), `t113`, `t116` : 0 erreur JS.
- `t874sw.py` : mise à jour 8.6.0 → 8.7.4, cache unique v874a, données conservées, hors connexion OK.
