# Rapport de tests · 8.1.0-alpha

Environnement :

- Chrome (Playwright) sous Linux, serveur local, données fictives (« Classe exemple »).
- WebKit et appareils réels indisponibles.

## Tests réussis (exécutés)

| Test | Résultat |
|---|---|
| Syntaxe JS (`node --check`) et absence de `?.` / `??` | OK |
| Conservation des fonctions (`crawl2.py`) | 491 actions d'origine présentes dans le code (493 avec `ckTab` et `layOpen`). Les 182 actions visibles sur les écrans enseignants en 8.0.2 restent visibles en 8.1.0-alpha ; 0 disparue. |
| Exploration de 45 écrans enseignants (anciens + cockpit × 3 onglets, 7 univers, Paramètres) | 0 erreur JS |
| Navigation pendant une course (`tnav84.py`) | Chrono démarré par le vrai bouton du dock, puis clics réels sur les 5 boutons de navigation, une page d'univers et les Paramètres. Le chrono reste « running », le temps avance (1,3 → 5,8 s), le point vert s'affiche et l'onglet actif est marqué. |
| Ouverture par le code (`tpin.py`) | Pavé numérique réel, code 0000, fenêtre « nouveau code » passée par « Plus tard » : arrivée sur « Ma leçon du jour », barre de navigation visible |
| Changement de course pendant une course | Boutons du cockpit désactivés, comme dans la barre de courses existante |
| Non-régression `smoke.py` | 78 écrans + 7 en mode Terrain × 4 formats (téléphone, portrait, paysage, bureau) : 0 problème, 0 erreur JS |
| Jeux, évaluation élève, QR d'évaluation (`t80b.py`) | identique à 8.0.2 |
| Passerelles, QR aller-retour, observation, audio, VMA, jeux (`t84.py`) | OK, identique à 8.0.2 (voir ci-dessous) |
| Sauvegarde exportée puis restaurée depuis ⚙ Paramètres | OK ; données personnelles des élèves intactes |
| R01 (`tR01b.py`, `tR01c.py`) | 2e course calculée et archivée avec ses propres données |
| Mise à jour du service worker 8.0.2 → 8.1.0-alpha (`t810sw.py`) | Nouveau cache v810a, ancien supprimé, classe et carnet conservés, nouvelles images servies, fonctionnement hors connexion |
| Comparaison de versions | 8.1.0-alpha > 8.0.2 ; 8.1.0 > 8.1.0-alpha |
| Parcours (`parcours.py`) | 11 parcours réalisés et écran d'arrivée vérifié, sur les 2 versions |
| Performance (`perf84.py`) | Rendus comparables à 8.0.2 |

## Tests adaptés

`t80.py` cherchait la sauvegarde dans « Fiches PDF, export & code ». Elle a été déplacée, comme prévu par la matrice de reclassement. Le test a été adapté (`t84.py`), avec une seule ligne modifiée et les vérifications inchangées.

## Résultat identique à 8.0.2, donc non dû à cet incrément

Le contrôle C4 de `t80.py` (fenêtre d'évaluation) renvoie `[False, 0]` sur les deux versions. Ce test suppose un réglage d'évaluation désactivé par défaut ; il est à revoir.

## Tests non exécutés ou bloqués

| Test | Raison |
|---|---|
| WC-01, WC-02, MOT-13 | Protocoles non fournis |
| iPad mini 2 / iOS 12.5.7 | Aucun appareil ni moteur WebKit. Compatibilité **non validée** ; seule la syntaxe JS est contrôlée. |
| Exports PDF ouverts dans un lecteur | Non refait pour cet incrément : le générateur n'a pas été modifié |
| Lecteurs d'écran | Non testé |
