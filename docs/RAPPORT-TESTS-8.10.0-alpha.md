# Rapport de tests · 8.10.0-alpha (12 décembre 2026)

Données fictives uniquement. Navigateur : Chrome sans interface (Playwright). L'iPad mini 2 / iOS 12.5.7 n'a pas été testé sur l'appareil : la compatibilité n'est vérifiée que par relecture du code (aucune syntaxe récente ajoutée).

| Test | Résultat |
|---|---|
| Parcours 82 écrans × 4 formats (téléphone, tablette portrait et paysage, ordinateur) | 0 problème, 0 erreur JS, 0 message console |
| t143 : console, mode relecture (10 → 20 colonnes), nom/prénom figés après défilement, leçon du jour, création hors séquence puis enregistrement en séance 9, Chrono (programme + piliers, choix Animer), Carnet avant/après, synthèses par type | conforme, 0 erreur |
| t104 : doublons dans les univers | aucun |
| Régressions t84c, t90b à t96c, t108, t110, t112, t113, t116, t120c à t124c, t130c, t132 à t141 | 0 erreur |
| Mise à jour du service worker depuis la 8.6.0 (cache demi-fond-v8100a), données conservées, hors connexion | conforme |

Limite connue : t96c signale « seule la page 1 visible » pour la fiche PDF, limite du navigateur sans interface déjà constatée dans les versions précédentes.
