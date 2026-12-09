# Rapport de tests · 8.5.0-alpha (9 décembre 2026)

Tests automatisés avec Chrome (Playwright), sur des données fictives (classe exemple). Chaque test agit sur l'application par de vrais clics et de vraies saisies. Aucun test n'a été fait sur iPad (WebKit) : la compatibilité iPad mini 2 / iOS 12 n'est **pas validée**.

## Nouvelles fonctions

### `t90.py` · Séquence (fenêtre de séance, contenus, piliers, lancement, PDF)
- Réglage enregistré : Avant J − 3, Après J + 2.
- Le QR porte la séance prévue à J + 2 (aucune séance aujourd'hui).
- Contenus par catégorie :
  - le sélecteur Jeux liste les 5 jeux ;
  - l'ajout de « Gare aux loups » et de « VAMEVAL » fonctionne, ainsi que le retrait par ✕ ;
  - « ⚙ Régler » des Tests VMA ouvre `vma/cooper`.
- Piliers : 5 affichés (ceux retenus), 10 avec « Afficher tous ».
- « Ouvrir » absent. « ▶ Lancer la leçon du jour » n'apparaît que sur la séance datée du jour et ouvre la course.
- Le paquet QR contient `ld` (date de la leçon) et `win` [3, 2].
- Tablette élève avec horloge décalée (Avant / Pendant / Après) :

  | Moment | Avant | Pendant | Après |
  |---|---|---|---|
  | J − 2 | ouvert | fermé | fermé |
  | J | ouvert | ouvert | ouvert |
  | J + 2 | fermé | fermé | ouvert |
  | J + 3 | fermé | fermé | fermé |

- Bandeau des dates affiché à l'élève. À J − 2, l'écran de course est refusé (retour à l'accueil).
- Projet saisi à J − 2 et QR des saisies envoyé à J + 2 : le projet est daté du jour de la leçon.
- Ancien QR sans date : fonctionnement « jour du scan » inchangé.
- Visionneuse PDF : elle s'ouvre (cadre, « ✕ Fermer ») et se ferme. Elle a été testée aussi avec une vraie « Fiche du cycle » ; Échap la ferme.
- Erreurs JS : aucune.

### `t91.py` · Courses & séries
- Les trois types s'affichent. En durée fixe, ni réglage de balise ni ⏩ ⏪ ; la FCE visée reste.
- Passage à « Passage de balise » : signal à 60 s, réglages visibles, ⏩ ⏪ présents en course.
- Signal mis à 45 s, puis retour en durée fixe (signal mis de côté), puis retour en balise : 45 s retrouvés. Aucune donnée effacée.
- Le QR élève transmet le signal (`cx.balT` 45).
- Les exemples de course et les modèles de jeux sont absents. Sans modèle, la course du bac est proposée.
- « Enregistrer comme modèle » : 1 modèle, puis la liste s'affiche.
- Erreurs JS : aucune.

### `t92.py` · Présence, inaptes, carnet de l'inapte
- Absent et inapte : `runs` passe à faux et les deux élèves sont exclus des coureurs.
- L'inapte reçoit les groupes Bleus et Verts ; le bandeau « Présence du jour » est juste.
- « Tous » ne fait courir ni l'absent ni l'inapte.
- Cases du carnet inapte : réglage par défaut, puis modification (ajout de « conseil », retrait de « obs »).
- QR de séance : `pr` = {absent : 0, inapte : [bleus, verts]}.
- Tablette :
  - « Sarah Benali (inapte) » apparaît dans la liste du carnet ;
  - son carnet affiche ses groupes, 12 élèves à suivre, les cases demandées et aucune série de course.
- La saisie (rôle, remarque sur un élève, conseil) est transmise dans le QR des saisies, puis lue par l'enseignant.
- « Tout le monde présent » remet chacun en coureur et efface les responsabilités.
- Erreurs JS : aucune.

### `t93.py` · Échauffement
- Onglet présent dans Je prépare, avec 6 suggestions.
- Ajout de deux suggestions et d'un exercice personnel. Une durée passe à 45 s ; l'exercice ajouté est bien enregistré.
- Mode imposé : le paquet ne contient que l'échauffement imposé, avec l'exercice personnel.
- Séquence : la catégorie Échauffement liste les échauffements, et « ⚙ Régler » ouvre le menu Échauffement. L'ajout à la séance 1 fonctionne.
- Mode choix :
  - le paquet contient seulement les échauffements cochés ;
  - l'élève les voit, en choisit un et en voit les étapes (6) ;
  - l'enseignant lit « Échauffement choisi ».
- Retour au mode imposé : le carnet de l'élève affiche l'échauffement de la leçon.
- Erreurs JS : aucune.

### `t94.py` · Écran Contrats
- L'univers Les contrats a une seule entrée. Les adresses `projet/pilotage` et `projet/contrats` donnent le même écran : un onglet, les 3 parties, les raccourcis, « Forme du jour » et l'application en masse. La barre de chrono est masquée.
- Après chaque action (analyse d'un élève, attendu de classe à 80 %, détail d'un contrat, forme du jour), l'écran reste complet.
- Erreurs JS : aucune.

## Non-régression

Comparaison des sorties avec la 8.4.2-alpha (mêmes tests, même machine).

| Suite | Résultat |
|---|---|
| `smoke.py` | 78 écrans + 7 en mode Terrain × 4 formats (téléphone, iPad portrait, iPad paysage, ordinateur) : 0 problème, 0 erreur JS. Le même message console 404 qu'avant (ressource absente du serveur de test). |
| `t84.py` | Sortie identique à la 8.4.2 (y compris C4 [False, 0], déjà signalé, anomalie 7). |
| `tR01b.py`, `tR01c.py` | Correctif R01 : vérification juste, courses distinctes. |
| `t80b.py` | Évaluation élève transmise, 0 erreur. |
| `t85`, `t86`, `t86b`, `t87`, `t88`, `t89` | Mêmes résultats que la 8.4.2, sauf l'horodatage et les écarts voulus : un seul onglet Contrats ; un panneau « Carnet de l'élève inapte » en plus. 0 erreur JS. |
| `crawl2.py` (45 écrans) | 0 erreur. Aucun gestionnaire d'action retiré du code. Disparus de l'écran, comme demandé : `pgGo` (« Ouvrir »), `preset` et `distPreset` (exemples de course), et `bal` sur une course à durée fixe sans signal. |
| `t850sw.py` | Mise à jour 8.4.2 → 8.5.0 par le service worker : nouveau cache seul, version affichée 8.5.0, classe, PIN et carnet personnel conservés, images rechargées, application disponible hors connexion. |

## Syntaxe iOS 12

Aucun `?.`, `??` ni spread d'objet dans le code. `flatMap` était déjà présent avant (16 occurrences, inchangé).

## Non testé

- iPad mini 2 / iOS 12, réel : fenêtre de séance, visionneuse PDF (risque d'affichage limité à la première page), saisie dans le carnet de l'inapte.
- Lecture des QR par la caméra (seuls les paquets sont testés).


## Ajout 8.5.1-alpha · VAL-01

### `t96.py` · Vérifier cet appareil
Testé dans Chrome sur ordinateur : la vérification sur iPad reste à faire avec cet écran.
- Accès depuis Paramètres (enseignant) et depuis ⓘ À propos (élève).
- Vérifications automatiques exécutées, et l'écran revient ensuite sur l'autotest. Résultats :
  - stockage, QR compressé (1 QR, 194 ms) et QR « mode photo » (7 QR, 511 ms) relus à l'identique ;
  - calcul des jours juste, changements d'heure compris ;
  - fiche PDF fabriquée ; enregistrement en 0,7 ms ; écrans affichés en 25 à 58 ms.
- Grille : une réponse « Échec » avec une note est reprise dans le rapport. Le rapport ne contient aucun nom d'élève de la classe.
- La fiche de test s'ouvre et se ferme. Copie et son se déclenchent sans erreur. Les données de la classe ne sont pas modifiées.
- Erreurs JS : aucune.

### Non-régression 8.5.1
- `t84.py` : sortie identique à la 8.5.0.
- `t90` à `t94` : 0 erreur JS.
- `smoke.py` : 79 écrans (diag compris) × 4 formats, 0 problème, 0 erreur JS.
- `t851sw.py` : mise à jour de 8.5.0 vers 8.5.1 réussie ; données conservées ; application disponible hors connexion.


## Ajout 8.5.2-alpha · illustrations
- `shots92.py` (iPad 1024 × 1366 et téléphone 390 × 844) : les 6 bandeaux s'affichent (Séquence, Échauffement, Présence, Passage de balise, Contrats, carnet de l'inapte) ; aucune image manquante (aucune réponse 4xx sur /img/), aucune erreur JS. Contrôle visuel des captures.
- `t84` : sortie identique. `t90` à `t94` et `t96` : 0 erreur JS.
- `smoke.py` : 79 écrans × 4 formats, 0 problème, 0 image sans texte de description.
- `t852sw.py` : mise à jour 8.5.1 → 8.5.2. Cache unique v852a ; image remplacée servie dans sa nouvelle version (ex-marche.webp 45 940 octets, identique au fichier publié) ; nouvelle image en cache ; données conservées ; hors connexion OK.
