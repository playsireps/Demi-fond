# Rapport de tests · 8.4.0-alpha (PED-03 régularité et stratégies)

Environnement : Chrome (Playwright), données fictives, horloge simulée, appuis réels sur les tuiles. WebKit et appareils réels indisponibles.

## Tests fonctionnels (`t87.py`) : réussis

### Les élèves A, B et C du prompt

Réglages : 600 m en 210 s, plots tous les 100 m, VMA 12, attendu de 80 à 90 %.

| Élève | Stratégie observée | CV | Début → fin | Amplitude | Temps moyen (mini / maxi) | Segments dans l'attendu |
|---|---|---|---|---|---|---|
| A | Allure régulière | 0,0 % | 0 % | 0 s / 100 m | 35 s (35 / 35) | 100 % (≈ 3:30) |
| B | Départ rapide puis ralentissement | 20,7 % | −61,9 % | 20 s / 100 m | 35 s (25 / 45) | 17 % (≈ 0:38) |
| C | Accélération progressive | 20,7 % | +61,9 % | 20 s / 100 m | 35 s (25 / 45) | 17 % |

La vitesse moyenne est identique pour les trois : 10,3 km/h, soit 86 % de VMA.

### Autres vérifications

| # | Vérification | Résultat |
|---|---|---|
| 2 | Stratégie attendue « accélération progressive » pour C (liste réelle dans le pilotage) | C devient conforme (✓) ; la référence attendue suit la stratégie (80 % au début, 90 % à la fin) ; sur le graphique, polygone évolutif à la place de la bande |
| 3 | Colonne Régularité du pilotage | « CV 0,0 % · Allure régulière », « CV 20,7 % · Départ rapide puis ralentissement », « Accélération progressive ✓ », « non mesurable » |
| 4 | Archivage | `rg` archivé (n, CV, évolution, stratégie, seuils) ; historique : stratégie et CV par élève |
| 5 | Seuils réglables (saisie réelle) | Ralentissement léger (35 → 38 s, −6,6 %, CV 3 %) : « ralentissement » avec un seuil de 5 %, « régulière » avec un seuil de 10 % |
| 6 | Écran Passages & régularité | Tableau de la classe, graphique (bande attendue, 6 segments réalisés), 15 indicateurs, comparaison de toutes les courses de la séance |
| 7 | Élève sans temps de passage | « non mesurable » |
| 8 | Distances inégales (soucoupes de 50 m et plots de 100 m) | Temps moyen non calculé ; allure normalisée 37,5 s / 100 m ; CV calculé sur les allures |
| 9 | Tablette élève | « Stratégie attendue : accélération progressive » affichée |
| 10 | Course fractionnée (2 séries) | 8 segments, « Allure régulière » ; séparation S2 sur le graphique |

## Non-régression : réussie

| Test | Résultat |
|---|---|
| `smoke.py` (78 écrans + 7 en mode Terrain × 4 formats) | 0 problème, 0 erreur JS |
| Exploration de 45 écrans enseignants | 0 action d'origine disparue (505 actions), 0 erreur |
| PED-01 (`t85.py`), PED-02 (`t86.py`, `t86b.py`) | Résultats identiques (4 cas, A/B/C, départ différé, rattrapage, double appui), 0 erreur |
| Navigation pendant une course, `t84.py`, `t80b.py`, R01 | Identiques |
| Mise à jour 8.3.0-alpha → 8.4.0-alpha | Cache v840a, données conservées, fonctionne hors connexion |
| Rendu avec 30 élèves et 240 passages (processeur ralenti 6 fois) | Passages & régularité 130 ms ; Pilotage 156 ms |

## Non exécutés ou bloqués

| Test | Raison |
|---|---|
| WC-01, WC-02, MOT-13 | Protocoles non fournis |
| iPad mini 2 / iOS 12 | Pas d'appareil. Syntaxe contrôlée. Rendu des écrans d'analyse à mesurer (130–160 ms simulés avec 30 élèves). |
| Exports PDF avec graphiques d'allure | Pas encore intégrés aux fiches PDF |

## 8.4.1-alpha · retrait des doublons (`t88.py`) : réussi

| Vérification | Résultat |
|---|---|
| Boîte à outils de l'élève | 4 calculateurs ; « Calculateur de la classe » et « Table % VMA » absents |
| « Avant » (élève) | « 🧮 Calculateur d'allure » ouvre le calculateur commun (% VMA) ; retour vers Avant |
| Ressources (enseignant) | 4 calculateurs communs et la boîte à outils complète ; ouverture, puis retour vers Ressources |
| Les contrats | Onglets : Pilotage & attendus, Contrats des élèves, Projet de l'élève |
| Anciennes adresses (`projet/calcul`, `projet/table`, `outilsEl` mémorisé) | Redirigées vers les calculateurs communs |
| Ancien menu (Plan complet) | Plus de mention du calculateur ni de la table ; « Outils pour les élèves » → Cartes de compétences |
| % de VMA proposé à la création des séries | Inchangé (table conservée : 100 % pour 6 min, 85 % pour 20 min) |
| Non-régression | `smoke` 4 formats, `t84`, `t80b`, R01, PED-01/02/03, navigation : 0 erreur ; mise à jour 8.4.0 → 8.4.1 OK |
| Actions disparues | Uniquement celles des écrans retirés : `addPt`, `delPt`, `resetPt`, `calcAuto`, `outOpen` |
