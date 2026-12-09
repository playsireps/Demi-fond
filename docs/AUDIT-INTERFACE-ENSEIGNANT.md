# Audit de l'interface enseignant · Demi-fond (RunNEPS Essentiel)

Date : 8 décembre 2026. Auteurs du projet : Emilie BIDAULT et Quentin DELISLE (crédits historiques : Romain CHAUVIRE).
Chantier : UX-01, inventaire exhaustif. Aucune modification de code dans ce chantier.

## 1. Base auditée

Les archives originales RunNEPS, les rapports d'audit et la feuille de route R01–R33 **ne sont pas joints** à la conversation. L'audit porte donc sur la **dernière version disponible : Demi-fond 8.0.2**, publiée sur playsireps/Demi-fond (commit 820fc82).

Elle contient le correctif R01 sous la forme d'une **seule** fonction `withCourse`, qui accepte un identifiant ou un objet course. Le prompt mentionne `withCourse` **et** `withCourseObject` : votre correctif RunNEPS renomme donc la seconde fonction. Les deux correctifs donnent le même comportement, mais leurs noms diffèrent. Il faudra les aligner à réception de vos archives.

## 2. Méthode

### Exploration réelle

Chrome piloté par Playwright, sur tablette 1024 × 1366, avec les données fictives de la « Classe exemple » (20 élèves).

- 36 écrans et onglets enseignants ont été ouverts un par un.
- Pour chacun, l'outil relève les boutons, les actions, les champs et les listes déroulantes visibles.
- Résultat : 0 erreur JS.

### Analyse statique du code

L'analyse statique a recensé :

- toutes les actions déclarées (`data-action`) ;
- la fonction qui affiche chaque action ;
- le code qui traite chaque action, à partir duquel j'ai déduit les données touchées ;
- les appels de fenêtres modales.

### Limites

- Les **états** d'écran (chrono lancé, départs différés en cours, jeux en cours de partie) n'ont pas tous été parcourus.
- 311 actions n'apparaissent que dans ces états, dans des modales ou dans l'espace élève. Elles sont inventoriées par analyse statique, signalées « vu_en_exploration = non ».
- La colonne « données utilisées » est déduite par mots-clés dans le code : c'est une **indication**, pas une preuve.

Scripts fournis : `crawl.py`, `inventory.py`, `classify.py`, `csvs.py`.

## 3. Chiffres : historique et mesure actuelle

| Élément | Audit historique | Mesure 8.0.2 | Commentaire |
|---|---|---|---|
| Écrans enseignants | 47 | 36 écrans / onglets + 37 modales | Méthode historique inconnue. 47 inclut probablement des états ou des sous-écrans. |
| Actions distinctes | 491 | **491** | Identique (analyse statique). Dont 180 visibles sur les écrans enseignants explorés. |
| Boutons | 794 | 845 distincts par écran (2 436 occurrences visibles) | Les écarts viennent des boutons répétés par élève, neutralisés ici. |
| Fenêtres modales | 38 | **37** appels + 1 définition = 38 occurrences | Concordant. |
| Champs de saisie | 253 | 292 distincts par écran | Ordre de grandeur cohérent. |
| Listes déroulantes | 55 | 31 distinctes par écran (46 visibles) | Écart à expliquer avec le protocole historique. |

## 4. Structure actuelle

L'accueil enseignant compte 9 cartes en 4 familles, plus « Nouvelle classe », « Verrouiller » et « Aide ».

| Famille | Cartes |
|---|---|
| Préparer les apprentissages | ① Élèves et projets ; ② Contexte d'enseignement |
| Animer sur le terrain | ④ Leçon du jour ; ⑤ Tests VMA ; ⑥ Jeux |
| Évaluer et suivre | ③ Piliers & maîtrise ; ⑦ Résultats et bilans |
| Partager avec les élèves | ⑧ Tablettes élèves ; Outils pour les élèves |

- **Navigation permanente** : Accueil, Menu, contraste, verrou (barre du haut) et dock de course (chrono, fin de série, piliers).
- **Volume** : l'écran le plus chargé est « Séquence » (360 boutons visibles), suivi de Zombie Frac' (335) et de la Leçon du jour (188).

## 5. Doublons de navigation et incohérences

1. **Calculateur et table % VMA** : la carte ① les annonce, alors qu'ils sont rangés dans « Outils pour les élèves ». Un même écran (`projet`) sert à deux sections.
2. **Paramétrage du cycle** : c'est une vue « Préparer » (`prep/cycle`), affichée dans la section « Piliers & maîtrise ».
3. **Grille et Fiches de fin de cycle** : on y accède par une vue `evaluation` qui redirige vers `piliers` ; il y a donc deux chemins pour le même écran.
4. **« Fiches PDF, export & code »** mélange des usages différents :
   - exports pédagogiques (PDF, CSV) ;
   - sauvegardes techniques (exporter, restaurer) ;
   - sécurité (changer le code) ;
   - partage de classe avec un collègue.
5. **Barème & pénalités** est rangé dans « Contexte d'enseignement », alors qu'il sert surtout aux bilans.
6. **Modèles de jeux** :
   - on les trouve à la fois dans « Courses & séries » et dans chaque jeu ;
   - la conversion jeu → course est automatique (`syncGameCourses`) et doit être préservée.
7. **Retour au menu** : il faut repasser par « Menu », car il n'existe ni contexte actif persistant, ni navigation directe entre familles.

Aucune **fonction métier** n'est en double. Les doublons concernent uniquement la navigation.

## 6. Ce qui existe, ce qui est à améliorer, ce qui est à créer

| Besoin du prompt | Existe | À améliorer | À créer |
|---|---|---|---|
| Classes, élèves, équipes, présences, import CSV | ✓ | regroupement dans « Mes élèves » | groupes de besoin explicites, binômes |
| Fiche individuelle transversale | — | — | **à créer**, à partir des données existantes |
| Séquence, cycle, piliers | ✓ | lien séquence ↔ leçon | objet « leçon » (voir §8) |
| Paramétrage des courses, départs, sons, piste | ✓ | regroupement | — |
| Bibliothèque (jeux → modèles de course) | ✓ partiel | classement par objectif, intensité… | filtres de bibliothèque |
| Contrats attendus / choisis | ✓ modes « imposé » **ou** « choisi » | — | **attendu ≠ projet ≠ validé**, hiérarchie classe → groupe → élève, fourchettes, 3 écarts |
| Tableau de pilotage des contrats | ✓ partiel (liste des contrats, statut ok / proche / loin, seuils fixes) | seuils paramétrables | colonnes Attendu / Projet / Validé / Réalisé / Régularité, filtres |
| Chrono, plots, tours, départs différés, All finishers | ✓ | — | **horodatage des plots** (les tours en course à distance le sont déjà) |
| Temps intermédiaires, régularité | ✓ tours en distance seulement | — | événements de passage, indicateurs, graphiques |
| Évaluation, piliers, auto / co-évaluation, barème | ✓ | regroupement dans « J'évalue » | distinction performance / projet / allure / autonomie / progression |
| QR de séance et récupération | ✓ | — | transmission des attendus individualisés, du RPE, des passages |
| Exports PDF et CSV | ✓ | séparation pédagogique / technique | régularité dans les exports |
| Paramètres techniques | dispersés | regroupement dans un menu secondaire | — |
| Cockpit « Ma leçon du jour » Avant / Pendant / Après | — | — | **à créer**, à partir des indicateurs réels |

## 7. Parcours enseignants (avant refonte)

Ces nombres sont **comptés sur la structure de navigation relevée** : cible réelle de chaque carte et de chaque onglet, au départ de l'accueil enseignant. Ce ne sont pas des parcours chronométrés.

| Parcours | Clics de navigation | Changements d'écran | Friction relevée |
|---|---|---|---|
| Créer une classe | 1 (+ saisie du nom) | 1 | — |
| Préparer une séquence | 2 (carte ② → Séquence) | 2 | arrivée sur « Piste & plots » |
| Construire une leçon | 3 (② → Courses & séries → Séquence) | 3 | séquence et courses sur deux onglets |
| Individualiser les attendus | 2 (① → Contrats) | 2 | impossible au sens du prompt : attendu et projet confondus |
| Consulter les projets élèves | 3 (① → Contrats → Projet de l'élève) | 3 | — |
| Lancer une course | 2 (④ → départ) | 1 | aucune vérification préalable des contrats |
| Saisir un passage | 1 appui | 0 | pas d'horodatage du plot |
| Analyser la régularité | — | — | **impossible** pour les plots |
| Consulter une fiche individuelle | ≥ 5 écrans | ≥ 5 | données dispersées (classes, contrats, bilans, piliers, carnet) |
| Évaluer | 2 (③ → onglet) | 2 | — |
| Produire un bilan PDF | 3 (⑦ → Fiches PDF → bouton) | 2 | mélangé avec sauvegardes et code |
| Préparer la leçon suivante | 3 et plus (Menu → ② → Séquence) | 3 | pas de lien depuis les résultats |

Les mesures « après » seront faites sur la version modifiée, par le même protocole.

## 8. Modèle de données : points structurants

- **Pas d'objet « leçon »** : une séance est une date (`todayKey()`) plus les courses de la classe. Créer un objet leçon (`{id, date, classe, séquence, courses, objectif, présences}`) clarifierait le cockpit.
  - La migration peut être **additive** : les anciens historiques restent rattachés à leur date sans être modifiés.
- **Contrats** : les `targets` d'une course mélangent l'attendu et le choix de l'élève, selon le mode. Pour séparer attendu, projet et validé, il faut **ajouter** de nouvelles structures sans réécrire `targets`, pour préserver les QR, les points et les jeux.
- **Passages** : `counts` n'est pas horodaté. Il faut **ajouter** un journal d'événements parallèle (proposition : `race.ev[sid] = [[t, période, type, annulé]]`), en gardant `counts` comme source du comptage.

## 9. Risques, dépendances, blocages

| Risque | Niveau | Parade |
|---|---|---|
| Interrompre ou ralentir le chrono en changeant d'écran | Très élevé | Chrono indépendant du rendu (déjà le cas : `chrono.startedAt`) ; tests de navigation pendant une course |
| Casser les paquets QR (versions mixtes de tablettes) | Élevé | Champs ajoutés optionnels, `v` inchangé, tests 8.0.2 ↔ nouvelle version |
| Écraser des contrats existants | Élevé | Nouvelles structures en parallèle, aucune réécriture de `targets` |
| Perdre une fonction en déplaçant les écrans | Élevé | Matrice de reclassement ; test automatique « les 491 actions restent joignables » |
| Données faussées par R01 sur une autre branche | Moyen | Aligner `withCourse` / `withCourseObject` avant tout chantier |
| Performance iPad mini 2 (fichier de 1,9 Mo, écran Séquence à 360 boutons) | Moyen | Mesure de rendu avant / après ; pas de recalcul à chaque appui |

### Blocages

1. Sans la feuille de route R01–R33, je ne peux pas rattacher les chantiers aux micro-phases officielles.
2. Sans les protocoles WC-01, WC-02 et MOT-13, je ne peux pas les rejouer.
3. La compatibilité iPad mini 2 ne peut pas être validée ici : WebKit n'est pas disponible et l'environnement n'a aucun appareil réel.
