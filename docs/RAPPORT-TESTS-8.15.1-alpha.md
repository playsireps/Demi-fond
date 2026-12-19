# Rapport de tests · 8.15.1-alpha (19 décembre 2026)

Données fictives (classe exemple, course de balise 6 × 1 min, signal toutes les 60 s). Chrome sans interface (Playwright). iPad mini 2 non testé sur l'appareil.

| Test | Résultat |
|---|---|
| t174 : élève A (1 avance, 2 retards, 1 arrêt) → 3/6 validées, 3 pts, 3 perdus, contrats 3/1/2, 0 m ; élève B (1 avance) → 5/6, 5 pts, 1 perdu, contrats 5/1/0 ; élève C → 6/6, 6 pts ; option pénalités en plus : points et pertes recalculés ; « Toutes les courses » : « ni distance ni vitesse » pour une balise seule, « −6 perdu(s) » sous le total ; réglage « points par série validée » ; fiche PDF de l'élève A vérifiée en image | conforme, 0 erreur |
| Parcours 83 écrans × 4 formats | 0 problème, 0 erreur JS |
| Régressions (t84c à t173, dont tuiles de balise t120e, t141e) | 0 erreur |
| Mise à jour du service worker (demi-fond-v8151a), hors connexion | conforme |
