# Rapport de tests · 8.7.2-alpha (9 décembre 2026)

Chrome (Playwright), données fictives, vrais clics. Pas de test sur un iPad réel (voir VAL-01).

## Auto et co-évaluation (`t113.py`)
- Réglages : piliers au choix (2), critères masqués, remarque activée, binôme prévu, critère ajouté avec un descripteur.
- Tablette élève (QR de séance) : 2 piliers choisis + le critère ajouté ; pas de critères à observer ; descripteur du critère affiché ; co-évaluation limitée au binôme (1 camarade au lieu de 19).
- Remarque de l'élève transmise et affichée côté enseignant, avec la colonne du critère ajouté.

## Contrats (`t113.py`)
- Ordre : Attendus, Projet de course (choisi par l'élève), Suivi individualisé ; pilotage et détail repliés par défaut.
- Validation d'un élève (valeur proposée automatiquement, marquée comme telle), puis « Valider pour tous » : 20 / 20 ; « Valider pour toute la classe » depuis les attendus : 20 / 20.
- Détail et suivi individualisé s'ouvrent à la demande ; l'ancien lien « pilotage » ouvre directement le suivi.
- Contrat imposé : pas de bouton de validation, explication affichée.

## Accueil (`t115.py`)
- Encadré « Conditions d'enseignement » après « Objectif de la leçon » ; la ligne « Piste » a quitté la liste Avant ; « 🏟 Régler » ouvre Piste & plots.

## Non-régression
- `smoke.py` : 80 écrans × 4 formats, 0 problème, 0 erreur JS.
- `t84c.py` : identique à la 8.7.1.
- `t90`, `t91`, `t92c`, `t93c`, `t94`, `t96c`, `t104`, `t108`, `t110`, `t112` : 0 erreur JS.
- `acts87.py` : 152 actions dans le parcours ; celles du tableau de pilotage (valider, ajuster, analyse, filtres) n'apparaissent qu'une fois le suivi individualisé ouvert, ce que vérifie `t113.py`.
- Anglais (`crawlEn.py`, `enover.py`) : 0 erreur, aucun débordement ; dictionnaire réembarqué (2 084 phrases).
- `t872sw.py` : mise à jour 8.6.0 → 8.7.2, cache unique v872a, données conservées, hors connexion OK.
