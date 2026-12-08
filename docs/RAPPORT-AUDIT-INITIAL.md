# Rapport d'audit initial · RunNEPS Essentiel, phase 1

Date : 8 décembre 2026. Auteurs du projet : Emilie BIDAULT et Quentin DELISLE (crédits historiques Demi-fond : Romain CHAUVIRE).

## 1. Archives analysées

| Attendu par le prompt maître | Reçu ? |
|---|---|
| Archives RunNEPS Essentiel (builds, correctif R01, évolution Gaming Performance, cockpit) | **Non** |
| Rapports d'audit existants | **Non** |
| Feuille de route R01 à R33 | **Non** |
| Protocoles des tests WC-01, WC-02, MOT-13 | **Non** |
| Course en durée CA5 | **Non** |

Les seuls fichiers joints sont d'anciennes archives : demi-fond-pwa_13.zip et les packs d'illustrations des étapes 2 à 9.

**Base analysée par défaut :** Demi-fond CA1 8.0.0, la version la plus récente de notre ligne, publiée sur playsireps/Demi-fond (commit ec31672). Les audits ont été faits sur une copie, sans modifier l'original.

Les points 3 (rapports et feuille de route) et 9 (correspondance avec R01–R33) ne peuvent pas être traités sans ces documents. Ils ne sont pas inventés ici.

## 2. Correctif R01 (deux fonctions `withCourse`)

### Constat sur 8.0.0

Le correctif **n'est pas présent**. Deux déclarations coexistent :

- ligne 14243 : `withCourse(cid, fn)`, l'originale, qui reçoit un identifiant ;
- ligne 16186 : `withCourse(c, fn)`, ajoutée en 7.2, qui reçoit un objet.

En JavaScript, la seconde déclaration remplace la première. Les appels qui passent `c.id` mettent donc `S.currentCourseId` à `undefined`, et `course()` revient silencieusement à la course 1.

### Fonctions touchées

| Fonction | Effet quand une leçon a plusieurs courses |
|---|---|
| `archive()` | **les courses 2 et suivantes sont archivées avec les plots de la course 1** |
| `evalAll()` | bilan multi-courses et export de synthèse faux |
| `cycleStats()` | statistiques de cycle faussées |
| `computeOffsets()` | décalages des départs différés et All finishers calculés avec la course 1 |

### Preuves fonctionnelles (Chrome, données fictives)

| Test | 8.0.0 | 8.0.1 corrigée |
|---|---|---|
| `withCourse(id de la course 2)` → course active | course 1 ✗ | course 2 ✓ |
| `withCourse(objet course 2)` | course 2 | course 2 ✓ |
| Plots cibles d'un élève (VMA 13,5) sur une course 2 à 70 % pendant 6 min | 11,5 (valeur de la course 1) ✗ | 19 ✓ |
| Archivage : course 1 = 3 plots par série, course 2 = 9 plots par série | course 2 archivée [3,3,3] ✗ | [9,9,9] ✓ |

Scripts : `tests/tR01.py`, `tests/tR01b.py`, `tests/tR01c.py`.

### Correctif appliqué (8.0.1)

Le correctif est minimal :

- une seule fonction `withCourse`, qui accepte un identifiant **ou** un objet course ;
- le doublon est supprimé.

Vérifications :

- `node --check` OK ;
- non-régression rejouée (78 écrans × 3 formats, QR, sauvegarde, audio, VMA, jeux, évaluation) : 0 erreur JS, résultats identiques à 8.0.0 ;
- mise à jour du service worker 8.0.0 → 8.0.1 : nouveau cache, données conservées, fonctionne hors connexion.

**Ce correctif peut différer de celui de votre build RunNEPS.** Il faudra comparer les deux à réception des archives.

### Historique déjà enregistré

Il n'est **pas recalculé** (consigne 25). Les données brutes de course restent intactes tant que la séance n'est pas réinitialisée. Une leçon à plusieurs courses archivée avec la 8.0.0 peut donc être archivée de nouveau.

Proposition non engagée : un repérage, sans correction, des entrées suspectes (même séance, compteurs identiques entre courses).

## 3. Modèle de données (existant)

### Données scolaires

Stockage : `localStorage["demifond-eps-v1"]` → `S`.

- **`S.settings.courses[]`** : `{id, name, type: "time"|"dist", periods: [{dur|dist, pct}], rest, start: {mode}}`.
- **`classe.races[courseId]`** (fonction `newRace()`) :

| Champ | Contenu |
|---|---|
| `counts[sid][p]` | plots par période, **sans horodatage** |
| `targets[sid][p]` | contrat élève en % VMA |
| `plotTargets` / `timeTargets` | contrats en plots ou en temps |
| `times[sid][p]` | `{t, end, laps[]}` (courses à distance) |
| `offsets` | décalages de départ |
| `lapMarks["sid:p"]` | instants des tours, mesurés sur le chrono général |
| `manual`, `flags` (pénalités) | — |
| `chrono` | `{status, startedAt, acc}` |

- **`S.history[]`** : instantané des réglages de la course (périodes, récupération, type, départ) et résultats par élève (VMA, compteurs ou temps). La VMA et les paramètres sont donc déjà figés à l'archivage, ce qui répond en partie à la consigne 25.

### Données personnelles

Stockage : `localStorage["demifond-eps-perso"]`. Elles sont strictement séparées et ne sont jamais transmises.

## 4. Fonctionnalités existantes (point 6)

| Domaine | Ce qui existe | Manque par rapport au prompt |
|---|---|---|
| **Contrats** | Deux modes, exclusifs : « choisi » (l'élève choisit % VMA, plots ou temps par période) et « imposé » (% de la période). Statut ok / proche / loin avec seuils fixes de 0,25 et 1 plot. Points de contrat. Liste des contrats en course à distance. | **L'attendu enseignant et le contrat choisi ne coexistent pas** : l'attendu est le % de la période, commun à la classe. Pas d'attendu par groupe ou par élève, pas de fourchette, pas de trace du projet initial, pas de validation ou d'ajustement, pas de calcul des 3 écarts, seuils non paramétrables. |
| **VMA** | Fiche élève, tests Cooper, demi-Cooper, VAMEVAL, Léger, Gacon, calculateurs, conversions % ↔ vitesse ↔ plots ↔ temps. | — |
| **Plots** | Compteur par élève et par période, annulation (pile `ui.undo`, 200 actions), vibration. | **Aucun horodatage** : la régularité par plot est impossible aujourd'hui. |
| **Tours** | Courses à distance : `lapMark` horodate chaque tour (instant du chrono général ; le temps individuel s'obtient avec le décalage), annulation. Courses en temps : tours déduits des plots. | Pas de temps de tour en course en temps. |
| **Chronomètres** | Chrono général de course ; départs commun, différés imposés, vagues, All finishers, libre ; arrivées et annulation. Chrono personnel séparé (espace perso). | — |
| **Bilans** | Bilan de course, multi-courses (`evalAll`), statistiques de cycle, graphique élève, questionnaire, Mon parcours EPS. | Faussé par R01 avant 8.0.1. |
| **Évaluation** | Piliers, compétences, niveaux de maîtrise, auto-évaluation élève transmise par QR, pénalités paramétrables. | — |
| **RPE** | Échelle à 5 niveaux avec illustrations ; ressenti dans le questionnaire et dans le carnet. | — |
| **Exports** | CSV de synthèse, impressions et PDF via le navigateur, sauvegarde JSON, partage avec un collègue (fusion `deepFill`). | — |

## 5. Échanges enseignant ↔ élève (point 7)

Ils passent **uniquement par QR, hors ligne, sans serveur**.

- **Enseignant → élève** : paquet séance `{k:"S"}` (courses, % et repères, suggestions facultatives). Cartes validées `{k:"C"}`.
- **Élève → enseignant** : paquet résultats (contrats, comptes, temps, auto-évaluation, questionnaire du carnet de séance). Ce paquet est découpé en plusieurs QR (`chunkQR`).

Il n'y a pas de synchronisation en temps réel. Le contrat choisi par l'élève peut remonter, mais il n'existe pas d'objet « attendu individualisé » à transmettre.

## 6. Risques de régression identifiés (point 8)

1. **Ajouter un horodatage aux plots** modifie la structure `counts` : il faut un tableau parallèle (`events`) plutôt que de transformer `counts`, sinon on casse les QR, l'archive, la fusion et la migration.
2. **Les départs différés et All finishers** : le temps individuel doit partir de l'offset, pas du chrono général. Le calcul des offsets dépendait de R01.
3. **Taille des QR** : envoyer les événements de passage multiplierait le nombre de QR. Il faut un format compact, ou les garder côté enseignant uniquement.
4. **Superposer attendu et choisi** : la logique « imposé / choisi » sert aussi aux points de contrat et aux jeux. Il faut une hiérarchie classe → groupe → élève **sans écraser `targets`**.
5. **iPad iOS 12** : pas de `?.`, de `??` ni de spread d'objet. La performance du tap ne doit pas souffrir d'un recalcul de régularité à chaque appui (calcul différé).
6. **Fichier unique de 1,86 Mo** : chaque lot doit être ciblé, avec comparaison de l'ensemble des actions d'un lot à l'autre (anomalie déjà vécue en 7.6).

## 7. Correspondance avec la feuille de route

Elle n'est pas faisable sans le document R01–R33. Les phases 2 à 8 du prompt sont des **propositions** : aucune n'a été engagée.
