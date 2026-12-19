# Rapport de tests · 8.14.3-alpha (15 décembre 2026)

Données fictives (classe exemple). Chrome sans interface (Playwright). iPad mini 2 non testé sur l'appareil.

| Test | Résultat |
|---|---|
| t172 : fiches PDF de la classe exemple (22 pages), page élève rendue en image : Course 1 (S1–S3) et Course 3 (F1) en deux groupes séparés par un écart et un trait, nom de chaque course sous son groupe | conforme, 0 erreur |
| Parcours 83 écrans × 4 formats | 0 problème, 0 erreur JS |
| t96c (diagnostic, fiche PDF), t141e, t161, t167, t170 | 0 erreur (limite connue du navigateur sans interface pour l'aperçu PDF multipage) |
| Mise à jour du service worker (demi-fond-v8143a), hors connexion | conforme |
