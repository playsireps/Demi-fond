# Architecture cible et navigation · espace enseignant

C'est une proposition, à valider avant toute intégration. Elle a été confrontée à l'inventaire réel (`MATRICE-RECLASSEMENT.csv`, `INVENTAIRE-EXHAUSTIF-ITEMS.csv`).

## Principe

Chaque fonction garde **un seul écran de référence et une seule logique de traitement**. Les univers, le cockpit et les raccourcis sont des **portes d'accès** vers ces écrans, jamais des copies.

## 1. Navigation permanente

Barre basse sur tablette et smartphone, barre latérale sur ordinateur.

| Bouton | Ouvre | Remarque |
|---|---|---|
| Accueil | Cockpit « Ma leçon du jour » | remplace le menu à cartes actuel |
| Élèves | Mes élèves (liste et fiche individuelle) | — |
| Leçons | Je prépare › Séquence et leçon du jour | — |
| **Chrono** | Leçon du jour, écran actuel `course` | bouton mis en avant ; ne relance ni n'arrête rien |
| Bilans | J'évalue › Résultats | — |

En plus :

- **Barre du haut** : classe active, course active, Paramètres (⚙), Verrouiller (🔒).
- **Contexte actif** : il est conservé d'un écran à l'autre (`S.currentClassId`, `S.currentCourseId`, qui existent déjà).
- **Chrono en cours** : changer d'écran ne l'arrête jamais. C'est déjà le cas aujourd'hui, car le temps est calculé depuis `startedAt`. Test réel en 8.0.2 : chrono lancé par script, puis 5 changements d'écran (Bilans, Courses, Piliers, Menu, retour) ; il est resté en marche et le temps a continué d'avancer (`tnavchrono.py`). Il faudra refaire ce test pour chaque bouton de la nouvelle navigation.

## 2. Cockpit « Ma leçon du jour »

Le bandeau permanent affiche la classe, la séquence, la leçon, la course, l'effectif, les présents, les coureurs sélectionnés et l'objectif.

### Indicateurs : disponibles maintenant ou après un chantier

| Onglet | Indicateurs calculables **dès maintenant** (données réelles) | Indicateurs **après** chantier |
|---|---|---|
| Avant | présents (`runs`), VMA renseignées / manquantes, courses programmées, piste, contrats saisis / manquants (mode actuel), QR de séance déjà généré | attendus individualisés, projets à ajuster (PED-01) |
| Pendant | course en cours, chrono, coureurs, plots et tours, contrats actuels, course suivante | temps intermédiaires, écarts en direct (PED-02) |
| Après | courses avec résultats, contrats atteints selon la règle actuelle (statut ok / proche / loin), tablettes récupérées, grilles à positionner, archivage | régularité (PED-03), ressentis RPE transmis (PED-06) |

Un indicateur qui n'est pas encore calculable n'est **pas affiché** : aucune valeur fictive.

Chaque ligne « à compléter » mène directement à l'écran de référence concerné. C'est la liste de préparation dynamique.

## 3. Les six univers et leurs écrans de référence

Ils sont détaillés écran par écran dans la matrice.

| Univers | Écrans de référence (code actuel) |
|---|---|
| **Mes élèves** | Classes & élèves (`prep/eleves`) · équipes / pelotons · Carnet de l'élève (`carnetcfg`) · **Fiche individuelle (à créer, PED-05)** |
| **Je prépare** | Séquence (`prep/prog`) · Courses & séries (`prep/courses`) · Piste & plots (`prep/piste`) · Signaux sonores (`prep/sons`) · Bibliothèque (modèles de jeux) |
| **Les contrats** | Contrats des élèves (`projet/contrats`) · Projet de l'élève (`projet/eleve`) · forme du jour · **Tableau de pilotage (PED-01)** |
| **J'anime** | Leçon du jour (`course`) · Tests VMA (`vma/*`) · Jeux (`exos/*`) · plan d'observation |
| **J'évalue** | Synthèse, Toutes les courses, Historique (`bilans/*`) · Piliers et maîtrise (`piliers/*`) · Paramétrage du cycle (`prep/cycle`) · Barème & pénalités (`prep/points`) |
| **Je partage** | QR de séance et Récupérer (`echange/*`) · Fiches PDF et CSV (partie pédagogique de `bilans/export`) · Cartes de compétences (`cartesProf`) |

- **Ressources transversales** : calculateur d'allure (`projet/calcul`), table % VMA (`projet/table`), boîte à outils commune. Ce sont des écrans uniques, ouverts par raccourci depuis les Contrats, les Courses et la Fiche élève.
- **Paramètres** (menu secondaire) :
  - Affichage : contraste, mise en page des réglages (`layModal`), mode Terrain ;
  - Sécurité : code, verrouillage ;
  - Données : exporter, restaurer, partager une classe avec un collègue ;
  - Application : version, installation, mise à jour ;
  - Aide ;
  - À propos : auteurs (Emilie BIDAULT et Quentin DELISLE).

## 4. Modes Bureau et Terrain

- **Mode Terrain** : le mode « Animer » existe déjà (leçon du jour en plein écran) et deviendra la base du mode Terrain.
- **Mode Bureau** : c'est la présentation normale.

Basculer d'un mode à l'autre ne change que la présentation, jamais les données.

## 5. Correspondance des chantiers

| Chantier | Nature | Modifie le modèle de données ? | Micro-phase officielle |
|---|---|---|---|
| UX-01 Inventaire | audit | non | **à rattacher** (feuille de route non fournie) |
| UX-02 Reclassement | navigation | non | à rattacher |
| UX-03 Navigation | navigation | non (préférences d'affichage seulement) | à rattacher |
| PED-04 Cockpit (indicateurs existants) | lecture seule | non | à rattacher |
| PED-01 Contrats | pédagogique | **oui** (attendu / projet / validé, ajout sans réécriture) | probablement R02 et suivantes |
| PED-02 Chronométrage | pédagogique | **oui** (journal de passages) | idem |
| PED-03 Régularité | calcul | non (lit PED-02) | idem |
| PED-05 Fiche individuelle | lecture seule | non | idem |
| PED-06 Échanges | QR | **oui** (champs optionnels ajoutés) | idem |
| UX-04 Bibliothèque | navigation et filtres | léger | idem |
| UX-05 Graphisme | présentation | non | idem |
| VAL-01 Validation | tests | non | transversal |

## 6. Ordre proposé

1. **Incrément A (UX-02, UX-03, PED-04 en lecture seule).** Il ne touche à aucune donnée : nouvelle navigation, univers, Paramètres et cockpit avec les seuls indicateurs déjà calculables.
   - Il sera livré sous le numéro 8.1.0-alpha.
   - Il sera mesuré par le même protocole de parcours que l'audit.
   - Il sera testé : les 491 actions doivent rester joignables.
2. **Incrément B (PED-01 puis PED-02, PED-03).** Ces chantiers modifient le modèle de données ; ils ne commencent qu'après votre accord et leur rattachement aux micro-phases officielles.
3. **Incréments suivants** : PED-05, PED-06, UX-04, UX-05.
