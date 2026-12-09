# Rapport de tests · 8.7.3-alpha (9 décembre 2026)

Chrome (Playwright), données fictives, vrais clics. Pas de test sur un iPad ni sur un téléphone réels.

## Nouveautés (`t116.py`)
- Menus : contenu de chaque univers conforme à la demande ; titre et onglet actif justes pour Observation, Piliers & maîtrise, Positionner, Évaluation de fin de cycle, Cartes, Historique, Synthèse.
- Contrats : « Attendus de l'enseignant », « Projet choisi par l'élève », « Suivi individualisé » ; le mot « pilotage » n'apparaît plus à l'accueil.
- Carnet : « Projets de course reçus » et « Carnets de séance reçus aujourd'hui », avec leur moment.
- Séquence : séances passées S1 et S2 en bas (repliées), S3 (aujourd'hui) en haut ; nombre de séances passé à 6 → 6 cartes ; plus de nombre de séances ni de moment dans Piliers & maîtrise.
- Positionner : par défaut piliers de la leçon (1 pilier) et fin de séance ; « Tous les piliers » → 5 ; « Chaque course » → 3 courses.
- Observation : auto-évaluation seule → plan « Qui observe qui » masqué ; observation choisie → plan affiché ; aucune occurrence de « co-observation ».
- Cartes : une carte d'origine retirée, une carte ajoutée ; après validation, l'élève voit « Coach bienveillant » dans sa collection.
- Boîte à outils : lexique retiré par l'enseignant → absent de la boîte élève.
- Langue imposée en anglais : tablette élève en anglais, sans choix de langue dans ses réglages.
- Table % VMA : affichée directement.
- Écoute (téléphone 390 × 844) : bouton 🔊 visible ; la page est lue en 5 phrases de 162 caractères au plus.

## Non-régression
- `smoke.py` : 80 écrans × 4 formats, 0 problème, 0 erreur JS.
- `t84c.py` : identique à la 8.7.2, sauf l'audio découpé en 10 phrases au lieu de 2 énoncés (voulu).
- `t90`, `t91`, `t92c`, `t93c`, `t94`, `t96c`, `t104` (aucun doublon), `t110`, `t112`, `t113` : 0 erreur JS.
- `t108` adapté (langue par boutons ; bouton 🔊 affiché par défaut) : 0 erreur JS.
- `acts87.py` : 90 écrans, 154 actions ; `crawlEn.py`, `enover.py` : 0 erreur, aucun débordement.
- `t873sw.py` : mise à jour 8.6.0 → 8.7.3, cache unique v873a, données conservées, hors connexion OK.
- Syntaxe : scripts compilés.

## À vérifier sur appareil réel
- Écoute sur iPhone et Android : mode silencieux coupé, volume monté.
