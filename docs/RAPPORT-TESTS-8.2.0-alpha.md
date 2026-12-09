# Rapport de tests · 8.2.0-alpha (PED-01 contrats)

Environnement : Chrome (Playwright), serveur local, données fictives. WebKit et appareils réels indisponibles.

## Tests fonctionnels PED-01 (`t85.py`, `t85kb.py`) : réussis

Saisies faites dans l'interface : champs, boutons, fenêtres de confirmation et de saisie.

### Données de test

Course de 6 min, plots tous les 50 m, élèves à VMA 10 km/h : 1 plot = 5 % de VMA, ce qui donne des valeurs exactes.

### Résultats

| # | Vérification | Résultat |
|---|---|---|
| 1 | Hiérarchie des attendus | Élève (70–72) › groupe Bleu (75) › classe (80–90) ; classe effacée → % de la série (85) |
| 2 | Trace du projet initial (saisie au clavier) | Aucune trace à la 1re saisie (85) ; conservée à 85 quand le projet passe à 92 |
| 3 | Validation | Statut « validé » et instantané du projet |
| 4 | Proposition d'ajustement | Projet **inchangé** (100) ; « Appliquer » après confirmation → contrat à 88, validé, initial 100 conservé |
| 5 | Les 4 cas du prompt (attendu / choisi / réalisé) | Voir tableau ci-dessous |
| 6 | Fourchette 80–90, projet 84, réalisé 90 | Écart projet/attendu 0 ; réalisé/projet +6 ; réalisé/attendu 0 → « Au-dessus du projet, encore dans l'attendu » |
| 7 | Tolérance réglable | 2,5 → 8 change l'analyse (« Projet adapté et maîtrisé ») |
| 8 | Filtres | Compteurs cohérents ; filtre « Projets manquants » : 16 lignes affichées pour 16 comptées |
| 9 | VMA absente | « VMA manquante : écarts non calculables », sans erreur |
| 10 | Mode « contrat imposé » | Écart réalisé/attendu seul (+5, −15, −5, +10) |
| 11 | Cockpit | « 4 attendu(s) défini(s) », « 4 projet(s) renseigné(s) sur 20 partant(s) » |
| 12 | Archivage | Instantané `ct` (attendu, source, projet, validé, réalisé, tolérance) ; inchangé après modification ultérieure des attendus et du contrat |
| 13 | Indépendance des courses | Autre course sans attendu → % de sa série ; copie vers les autres courses → attendu recopié |
| 14 | QR de séance → tablette élève | Champ `ct` présent ; attendus et proposition appliqués. Bloc « Ce que ton enseignant attend » avec vitesse et temps par plot ; un seul élève affiché. |
| 15 | Ancien QR sans `ct` | Accepté ; attendus vidés, aucune erreur |
| 16 | « Appliquer à tous » (saisie groupée) | Projet initial conservé |
| 16b | Contrat en plots et contrat en temps (course à distance) | 17 plots en 6 min à VMA 10 → 85 % (« contrat en plots ») ; temps visé sur 600 m → 80 % (« contrat en temps »), réalisé 90 %, tableau affiché sans erreur |
| 17 | Taille du QR de séance | 9 QR sans attendu ; 10 QR avec 20 élèves individualisés et validés (une course) |

### Les 4 cas pédagogiques du prompt

| Attendu | Choisi | Réalisé | Écarts (projet/att · réalisé/projet · réalisé/att) | Analyse affichée |
|---|---|---|---|---|
| 85 % | 85 % | 85 % | 0 · 0 · 0 | Projet adapté et maîtrisé |
| 90 % | 75 % | 75 % | −15 · 0 · −15 | Projet maîtrisé, différent de l'attendu |
| 85 % | 100 % | 80 % | +15 · −20 · −5 | Projet peut-être mal calibré : différent de l'attendu et non tenu |
| 85 % | 85 % | 95 % | 0 · +10 · +10 | Objectif dépassé : allure prévue non tenue |

## Non-régression : réussie

| Test | Résultat |
|---|---|
| `smoke.py` (78 écrans + 7 en mode Terrain × 4 formats) | 0 problème, 0 erreur JS |
| Exploration de 45 écrans enseignants | 0 erreur ; 0 action d'origine disparue (501 actions dans le code) |
| Navigation pendant une course (`tnav84.py`) | Chrono toujours en marche |
| `t84.py` : QR aller-retour, sauvegarde et restauration, passerelles, audio, VMA, jeux | Identique à 8.1 |
| `t80b.py` : jeux, évaluation élève | Identique |
| R01 | OK |
| Mise à jour 8.1.0-alpha → 8.2.0-alpha | Cache v820a, données conservées, fonctionne hors connexion |
| Rendu (processeur ralenti 6 fois) | Pilotage 88 ms, Contrats 101 ms, cockpit 62 ms, chrono 115 ms |

## Non exécutés ou bloqués

| Test | Raison |
|---|---|
| WC-01, WC-02, MOT-13 | Protocoles non fournis |
| iPad mini 2 / iOS 12 | Pas d'appareil ni de WebKit. Compatibilité **non validée** ; syntaxe contrôlée (aucun `?.`, `??` ni spread d'objet). |
