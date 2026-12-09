# Rapport UX · incrément A (8.1.0-alpha)

Chantiers couverts : UX-02 (reclassement), UX-03 (navigation), PED-04 (cockpit, en lecture seule).

## Ce qui a changé pour l'enseignant

### Navigation permanente

Une barre de navigation est toujours visible sous le titre, avec cinq accès :

- ⌂ Accueil ;
- 👥 Élèves ;
- 🗓️ Leçons ;
- ⏱ Chrono : en orange, avec un point vert quand une course tourne ;
- 📊 Bilans.

En haut à droite se trouvent ⚙ Paramètres et 🔒 Verrouiller.

### « Ma leçon du jour »

C'est le nouvel accueil.

- **Bandeau de contexte** : classe, séquence, leçon, course active, effectif et présents, partants, objectif.
- **Onglets Avant, Pendant, Après** : chaque ligne donne un état réel et un bouton vers l'écran à compléter.
- **Cartes des six univers** : un lien direct vers chaque écran de référence.

### Les univers

Les onglets en haut des écrans suivent les univers :

- **Je prépare** : Séquence, Courses & séries, Piste & plots, Signaux sonores ;
- **J'évalue · Résultats** et **J'évalue · Compétences** ;
- **Je partage** ;
- les autres univers, sur le même principe.

Le bouton de retour mène à la page de l'univers, et non plus à l'ancien menu.

### Paramètres

Les fonctions techniques quittent l'écran « Fiches PDF ». Elles sont regroupées dans Paramètres :

- affichage ;
- code et verrouillage ;
- sauvegarde, restauration et partage avec un collègue ;
- mise à jour et installation ;
- aide et crédits.

## Doublons de navigation traités

| Doublon relevé à l'audit | Traitement |
|---|---|
| Calculateur et table % VMA annoncés dans « Élèves et projets », rangés dans « Outils » | Rangés dans **Ressources**, avec un lien direct depuis le cockpit |
| Paramétrage du cycle (vue Préparer) affiché dans « Piliers » | Rangé dans **J'évalue · Compétences**, avec le barème |
| « Fiches PDF, export & code » mélangeait pédagogique et technique | Scindé : exports dans **Je partage**, technique dans **Paramètres** |
| Retour obligatoire par « Menu » | Navigation permanente et retour vers l'univers |

La vue `evaluation` redirige toujours vers `piliers` : elle n'a pas été retirée, pour ne pas casser d'éventuels liens internes.

## Parcours mesurés

Mesure par **vrais clics dans Chrome** (`parcours.py`), avec le même protocole pour les deux versions.

- **Départ** : l'écran d'arrivée après déverrouillage, soit l'ancien menu en 8.0.2 et « Ma leçon du jour » en 8.1.0-alpha.
- **Exception** : les deux derniers parcours partent de l'écran Synthèse.
- **Validation** : chaque parcours vérifie l'écran atteint.

| Parcours | Clics 8.0.2 | Clics 8.1.0-alpha | Écrans traversés (avant → après) |
|---|---|---|---|
| Créer une classe | 1 | 1 | 0 → 0 |
| Préparer une séquence | 2 | 1 | 2 → 1 |
| Construire une leçon (séquence + courses) | 3 | 2 | 3 → 2 |
| Ouvrir les contrats | 2 | 1 | 2 → 1 |
| Consulter les projets élèves | 2 | 1 | 2 → 1 |
| Lancer une course (ouvrir le chrono) | 1 | 1 | 1 → 1 |
| Évaluer (fin de cycle) | 2 | 1 | 2 → 1 |
| Produire un bilan PDF (ouvrir l'écran) | 2 | 1 | 2 → 1 |
| Récupérer les saisies élèves | 2 | 1 | 2 → 1 |
| Préparer la leçon suivante (depuis les résultats) | 3 | 1 | 3 → 1 |
| Revenir au chrono (depuis les résultats) | 2 | 1 | 2 → 1 |
| **Total** | **22** | **12** | **21 → 11** |

L'audit avait estimé 3 clics pour « Consulter les projets élèves » ; la mesure réelle en 8.0.2 donne 2. C'est corrigé ici.

### Non mesurés ou inchangés

- **Saisir un passage** : 1 appui, inchangé.
- **Analyser la régularité** et **fiche individuelle** : fonctions encore absentes (PED-02, PED-03, PED-05).
- **Ressaisies** : aucune ; la classe et la course actives sont conservées d'un écran à l'autre, comme avant.

### Points de friction restants

1. Sur téléphone, le cockpit est long : il faut faire défiler jusqu'aux univers.
2. Les écrans « J'évalue · Compétences » portent 7 onglets.
3. Le symbole ◐ du bouton contraste s'affiche mal dans la barre du haut (défaut de police existant).

## Performance

Temps de rendu d'un écran, en médiane sur 5 rendus, avec le processeur ralenti 6 fois.

| Écran | 8.0.2 | 8.1.0-alpha |
|---|---|---|
| Accueil enseignant | 77 ms (ancien menu) | 66 ms (cockpit) |
| Courses & séries | 71 ms | 62 ms |
| Leçon du jour | 116 ms | 120 ms |
| Synthèse | 108 ms | 112 ms |
| Page d'univers / Paramètres | — | 25 ms / 54 ms |
