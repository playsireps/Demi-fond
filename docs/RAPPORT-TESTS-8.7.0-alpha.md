# Rapport de tests · 8.7.0-alpha (9 décembre 2026)

Chrome (Playwright), données fictives, vrais clics. Pas de test sur un iPad réel : la compatibilité iOS 12 reste à confirmer avec VAL-01.

## Architecture enseignant (`t104.py`)
- Chaque carte des cinq univers ouvre le bon écran, avec le bon onglet actif, le bon bouton retour et le bon onglet de barre.
- Aucun écran en double entre univers.
- Les quatre jeux sont réunis sur une page « Jeux » ; chacun garde son écran.
- Anciens liens (`projet/pilotage`, `uni/contrats`, `params`, `prep/eleves` pour les groupes…) : ils mènent au nouvel emplacement (`t102.py`).

## Grilles, réussite d'une série, classe démo, réglages élèves (`t108.py`)
- Grille modifiée et nouvelle grille : enregistrées, transmises par le QR de séance et affichées dans le carnet élève.
- Réussite d'une série : le réglage d'origine donne exactement les mêmes couleurs qu'en 8.6 ; modes « plots » et « % » vérifiés, légendes à jour (« À 12 % près »).
- Classe démo supprimée (élèves, courses, historique), puis remise.
- Bandeau élève : « ⚙ Réglages » ; taille du texte, écoute, contraste ; le mode enseignant demande le code.

## Anglais des écrans élèves (`t110.py`, `crawlEn.py`, `enover.py`)
- Dictionnaire : 2 081 phrases (écrans parcourus + contenus des quiz, mini-BD, fiches, échelles, lexique). Nombres, dates, prénoms, noms de classe et d'équipe conservés.
- Parcours de 45 vues élèves et de leurs sous-écrans (séances, quiz, BD, cartes, fiches) en anglais : il ne reste en français que les prénoms et le texte par défaut des zones de saisie modifiables (affiché en anglais à l'écran).
- Choix conservé après rechargement ; retour au français immédiat ; mode enseignant toujours en français ; messages, fenêtres et voix (en-GB) traduits.
- Téléphone 390 × 844 en anglais : aucun débordement horizontal sur 29 écrans.

## Non-régression
- `smoke.py` : 80 écrans × 4 formats (79 en 8.6, + la page Jeux), 0 problème, 0 erreur JS, mêmes compteurs d'accessibilité qu'en 8.6.
- `crawl2.py` + `acts87.py` : les 19 actions qui n'apparaissent plus dans le parcours de 8.6 sont toutes atteintes à leur nouvelle place (Groupes & équipes, Observation, Table VMA, Paramètres › Données, Sécurité, Application) ; 6 nouvelles actions.
- `t84.py` : sortie identique (avec l'export ouvert dans Paramètres › Données).
- `t90` à `t96` : 0 erreur JS ; `t92` et `t96` adaptés aux nouveaux emplacements (statuts dans Classes & élèves, groupes de l'inapte dans Observation, VAL-01 dans Paramètres › Application) ; mêmes résultats.
- `t870sw.py` : mise à jour 8.6.0 → 8.7.0, cache unique v870a, données conservées, hors connexion OK.
- Syntaxe : scripts compilés, aucun `?.`, `??` ni spread d'objet ajouté ; `MutationObserver` et `Object.fromEntries` sont disponibles sur iOS 12.5.
