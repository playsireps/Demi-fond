# Rapport de tests · 8.6.0-alpha (9 décembre 2026)

Chrome (Playwright), données fictives, vrais clics. Pas de test sur un iPad réel (voir VAL-01).

## Accueil (`home94.py`, `t102.py`)
- Captures avant et après sur téléphone 390 × 844, iPad portrait 768 × 1024, paysage 1024 × 768 et ordinateur 1440 × 900 : aucun débordement horizontal, aucune erreur JS.
- Phrases d'accroche absentes. Intitulés identiques : En EPS / J'apprends avec ma classe. ; Mon entraînement / Je cours pour moi. ; Ma boîte à outils / Calculer, chronométrer, comprendre.
- Chaque tuile mène au même écran qu'avant : eps, perso, boîte à outils. Le bouton Aide ouvre « À propos ».
- Rendu sans `clamp()` (simulation iOS 12, valeurs de repli seules) : correct sur téléphone et iPad.
- Auteurs : signature « Emilie BIDAULT · Quentin DELISLE » ; À propos « Emilie BIDAULT et Quentin DELISLE », avec le crédit historique de Romain CHAUVIRE.

## Contrats dans « Je prépare » (`t102.py`)
- Univers « Je prépare » : Séquence, Courses & séries, 🎯 Contrats, Piste & plots, Signaux sonores.
- Écran Contrats : onglet « 🎯 Contrats » actif parmi les onglets de « Je prépare » ; retour « ← 🗓️ Je prépare » ; « Leçons » allumé dans la barre ; attendus et objectifs présents.
- Anciens liens : `projet/pilotage` mène à l'écran Contrats ; `uni/contrats` mène à « Je prépare » ; le bouton Contrats du cockpit fonctionne.

## Autres pages inchangées (`cmp94.py`)
Comparaison pixel par pixel avec la 8.5.3 (768 × 1024, version et signature masquées) :
- En EPS, Mon entraînement, Boîte à outils, Carnet, cockpit enseignant, Leçon du jour : 0 % de pixels différents.
- Paramètres : 0,18 %, dû à la ligne des auteurs mise à jour.

## Non-régression
- `smoke.py` : 79 écrans × 4 formats, 0 problème, 0 erreur JS.
- `crawl2.py` : 193 actions avant et après, aucune disparue ; aucun gestionnaire ni `data-action` retiré du code.
- `t84.py` : sortie identique.
- `t90` à `t94` et `t96` : 0 erreur JS ; `t94` montre l'onglet Contrats dans « Je prépare ».
- `t860sw.py` : mise à jour 8.5.3 → 8.6.0, cache unique v860a, données conservées, hors connexion OK.
- Syntaxe : aucun `?.`, `??` ni spread d'objet.
