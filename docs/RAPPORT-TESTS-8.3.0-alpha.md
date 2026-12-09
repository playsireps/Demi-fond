# Rapport de tests · 8.3.0-alpha (PED-02 chronométrage des passages)

## Environnement

- Chrome (Playwright), serveur local, données fictives.
- Horloge simulée (`Date.now` piloté) : les temps testés sont exacts.
- Appuis réels sur les tuiles, et sur les boutons de chrono, d'annulation et de correction.
- WebKit et appareils réels indisponibles.

## Tests fonctionnels (`t86.py`, `t86b.py`) : réussis

### Les élèves A, B et C du prompt

Réglages : 600 m en 210 s, plots tous les 100 m, VMA 12.

| Élève | Temps intermédiaires mesurés | Arrivée |
|---|---|---|
| A | 35 · 35 · 35 · 35 · 35 · 35 s (10,3 km/h, 86 % VMA à chaque segment) | 600 m en 210 s |
| B | 25 · 28 · 32 · 38 · 42 · 45 s | 600 m en 210 s |
| C | 45 · 42 · 38 · 32 · 28 · 25 s | 600 m en 210 s |

Les trois stratégies sont distinctes, pour une même performance finale. Écart au projet de A (86 %) : +0,1 s à +0,7 s, cumulés.

### Autres vérifications

| # | Vérification | Résultat |
|---|---|---|
| 2 | Affichage Essentiel / Intermédiaire / Expert | Le chrono reste « running » à chaque bascule. Intermédiaire : « ⏱ 45,0 s · attendu 35,3 ». Expert : « ↘ 38,0 · 42,0 · 45,0 s · 8,0 km/h · 67 % · att. +9,7 s ». |
| 3 | Rattrapage (plot de 105 s oublié, 2 appuis à 140 s) | Segment de 200 m en 70,3 s (10,2 km/h) ; segments suivants justes (34,7 s et 35 s) |
| 4 | Double appui accidentel (105 et 105,4 s) | Signalé « double appui probable », distance exclue des temps, intermédiaires restés à 35 s ; une fois annulé, compteur 5 |
| 5 | Bouton « Annuler » | Compteur corrigé ; passage marqué « annulé par Annuler » (gardé dans le journal) |
| 6 | « −1 correction » | Dernier passage actif marqué annulé ; compteur et distances cohérents |
| 7 | Saisie pendant une pause, chrono arrêté, après remise à zéro | Passage sans temps (pause, chrono arrêté, ancien départ exclu) ; le nouveau départ est chronométré seul |
| 8 | Passage oublié ajouté depuis le tableau | Compteur +1, passage sans temps, segment suivant mesuré sur 200 m |
| 9 | Passage annulé depuis le tableau | Compteur −1, passage gardé comme annulé |
| 10 | Course fractionnée (2 × 60 s, récupération 30 s) | Temps compté depuis le début de chaque série (20 s ; 22 s) |
| 11 | Course à distance, départs différés (10 s d'écart) | Tours à 50, 101, 153 s depuis le départ individuel (et non le chrono général) |
| 12 | Archivage | Passages compacts (« 350p 700p … ») ; historique : colonne « Passages chronométrés », « non mesurable » sinon |
| 13 | « Effacer cette course » | Journal vidé ; contrats, attendus et validations gardés (correctif 8.2) |
| 14 | Durée d'un appui (20 coureurs, 300 passages, mode Expert) | Médiane 1,9 ms, maximum 2,5 ms |
| 15 | Volume (30 élèves × 3 courses × 30 passages) | État +113 Ko ; sauvegarde 9,6 ms avec le processeur ralenti 6 fois |

## Non-régression : réussie

| Test | Résultat |
|---|---|
| `smoke.py` (78 écrans + 7 en mode Terrain × 4 formats) | 0 problème, 0 erreur JS |
| Exploration de 45 écrans enseignants | 0 erreur ; 0 action d'origine disparue (505 actions) |
| PED-01 (`t85.py`) | Identique : 4 cas, QR, archive, trace initiale |
| Navigation pendant une course | Chrono toujours en marche |
| `t84.py` (QR aller-retour, sauvegarde, jeux, VMA), `t80b.py`, R01 | Identiques |
| Mise à jour 8.2.0-alpha → 8.3.0-alpha | Cache v830a, données conservées, fonctionne hors connexion |

## Non exécutés ou bloqués

| Test | Raison |
|---|---|
| WC-01, WC-02, MOT-13 | Protocoles non fournis |
| iPad mini 2 / iOS 12 | Pas d'appareil ni de WebKit. Compatibilité **non validée** ; syntaxe contrôlée. Le coût de sauvegarde à chaque appui (≈ 10 ms simulés) est à mesurer sur l'appareil. |
| Départs « vagues » et « All finishers » | Ils passent par le même mécanisme de départ individuel (`distState`) que les départs différés, testé ; pas de test dédié |
| Temps de passage saisis sur une tablette élève | Enregistrés sur la tablette élève, mais pas encore transmis à l'enseignant (chantier PED-06) |
