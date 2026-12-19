# Rapport de tests · 8.15.2-alpha et 8.15.3-alpha (19 décembre 2026)

Données fictives (classe exemple). Chrome sans interface (Playwright). iPad mini 2 non testé sur l'appareil.

| Test | Résultat |
|---|---|
| t176 : cours du 12/12 → fiche datée « samedi 12 décembre 2026 », fichier demi-fond_fiches_Classe-exemple_2026-12-12.pdf ; une course du 05/12 → « · sam. 5 déc. » à côté de son nom ; sans jour enregistré → jour du dernier départ (10/12) ; lancement du chrono → jour du cours enregistré | conforme, 0 erreur |
| t177 : balise 6 × 1 min, attendu 85 % : élève VMA 13,5 avec un arrêt → 5 × 191 m = 956 m, 11,5 km/h, 191 m/min ; VMA 11 → 935 m ; VMA 14,5 → 1 232 m ; synthèse, cumul et fiche PDF vérifiés | conforme, 0 erreur |
| Parcours 83 écrans × 4 formats | 0 problème, 0 erreur JS |
| Régressions | 0 erreur |
| Mise à jour du service worker (demi-fond-v8153a), hors connexion | conforme |
