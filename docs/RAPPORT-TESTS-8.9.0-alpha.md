# Rapport de tests · 8.9.0-alpha (11 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel : la mesure du pouls par la caméra n'a été vérifiée ni sur un doigt réel, ni sur iPhone, iPad ou Android.

- `t133.py` (boîte à outils et outils) :
  - 6 familles, 16 outils, chacun avec sa description.
  - Ma vitesse : 400 m en 1:36 → 14,9 km/h, 4,15 m/s, 4:01 min/km, 111 % d'une VMA de 13,5 ; mesure gardée.
  - Fréquence cardiaque : 36 battements en 30 s → 72/min ; tapotement toutes les 800 ms → 75/min ; 14 ans → FC max 198 ; FCE à 60, 70, 80 % → 148, 160, 173 ; FC de repos et FC max enregistrées dans le carnet.
  - Algorithme de la caméra sur signaux simulés : 72 → 71, 110 → 110, et 45 à 180 battements/min retrouvés exactement avec du bruit et une harmonique (`t133b`) ; bruit seul rejeté (qualité 0,19 < 0,3).
  - Caméra simulée de Chrome (pas de doigt) : « Je ne vois pas ton doigt… », puis « Signal trop faible… » au bout de 25 s ; sans `getUserMedia` (anciens iPad en mode application) : message et renvoi vers le comptage.
  - Réglage enseignant : 21 cases (une par partie d'outil) ; calculateurs retirés → l'outil disparaît ; minuteur retiré → l'outil s'ouvre sur les intervalles.
  - 0 erreur JS.
- `t135.py` (carnet) :
  - Barre du haut : Accueil, Élèves, Leçons, Chrono, Carnet, Bilans ; onglet Carnet actif sur sa page.
  - Cases : tout coché au départ (« entièrement pré-rempli ») ; trois décochées → « en partie pré-rempli : l'élève prépare l'échauffement, les tests VMA, le bilan » ; « Tout laisser à l'élève » → tout libre ; l'aperçu montre les cinq parties à préparer.
  - Tablette : bouton « 📓 Mon carnet » ; échauffement de 5 exercices (7:30) ; série 3:00 à 85 % pour une VMA de 13,5 → 11,5 km/h, 574 m, 11,5 plots ; 620 m réalisés → 92 % ; 500 m à 90 % → 12,2 km/h, 2:28, un plot toutes les 15 s ; demi-Cooper 1 250 m → VMA 12,5 ; jeu et bilan choisis.
  - Paquet de saisies : l'entraînement préparé est transmis ; chez l'enseignant, tableau des entraînements reçus et mention dans Bilans.
  - 0 erreur JS.
- `t138.py` (réglages) : bouton « ⚙ Réglages » ; 7 réglages de l'application et 8 réglages pédagogiques, chacun ouvre le bon écran ; contraste toujours en mode Animer ; réglages de l'élève : taille du texte, contraste, « Ma tablette », nom du carnet. 0 erreur JS.
- `fr138.py` : écrans élèves en anglais (boîte à outils, Ma vitesse, Ma fréquence cardiaque, carnet préparé par l'élève, réglages) : plus aucun texte français.
- `t139m.py` : barre du haut à 6 onglets, page Carnet et carnet de l'élève sans débordement à 390 et 768 px.
- Syntaxe : aucune construction refusée par iOS 12 dans le code ajouté (`?.`, `??`, décomposition d'objet, lookbehind, `matchAll`, `replaceAll`, `File.text`).
- Non-régression : `smoke.py` 82 écrans × 4 formats, 0 problème ; `t84c`, `t90b` à `t96c`, `t104` (aucun doublon), `t108`, `t110`, `t112`, `t113`, `t116`, `t120`, `t121c`, `t122d`, `t123`, `t124c`, `t130c`, `t132` : 0 erreur JS ; `enover.py` : aucun débordement. `t96c` signale toujours la fiche PDF (limite du navigateur sans écran, déjà présente).
- `t890sw.py` : mise à jour 8.6.0 → 8.9.0, cache unique v890a, données conservées, hors connexion OK.
