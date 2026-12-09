# Guide enseignant · nouvelle navigation (8.1.0-alpha)

C'est une version expérimentale, à tester avant d'en faire usage avec une classe.

## Ouvrir l'espace enseignant

Saisissez votre code. L'application s'ouvre sur **⌂ Ma leçon du jour**.

## La barre de navigation (toujours visible)

| Bouton | Ce qu'il ouvre |
|---|---|
| ⌂ Accueil | Ma leçon du jour |
| 👥 Élèves | Classes & élèves (présences, VMA, équipes, import) |
| 🗓️ Leçons | Séquence, puis Courses & séries, Piste & plots, Signaux sonores |
| ⏱ Chrono | La Leçon du jour (chrono, plots, tours). Un point vert indique une course en cours. |
| 📊 Bilans | Synthèse, Toutes les courses, Historique |

En haut à droite :

- **⚙ Paramètres** : affichage, code, sauvegardes, partage avec un collègue, mise à jour, aide et crédits ;
- **🔒** : verrouiller.

Vous pouvez changer d'écran pendant une course : **le chrono continue**.

## Ma leçon du jour

- **Bandeau** : classe, séquence, leçon du jour (si elle est datée dans la Séquence), course active, effectif, présents, partants, objectif.
- **Avant** : présences, VMA manquantes, séance du jour, courses, piste, contrats renseignés, QR de séance.
- **Pendant** : gros bouton « Ouvrir le chrono », partants, contrats, état de chaque course, course suivante.
- **Après** : courses avec résultats, récupération des tablettes, synthèse, piliers du jour, enregistrement dans l'historique, préparation de la leçon suivante.

Chaque ligne a un bouton qui ouvre directement l'écran concerné.

## Les univers

En bas de l'accueil, les cartes **Mes élèves, Je prépare, Les contrats, J'anime, J'évalue, Je partage et Ressources** donnent accès à tous les écrans. Le bouton de retour de chaque écran ramène à son univers.

## Où sont passées les fonctions ?

| Avant (8.0) | Maintenant |
|---|---|
| Élèves et projets › Classes & élèves | Mes élèves (bouton Élèves) |
| Élèves et projets › Contrats / Projet de l'élève | Les contrats |
| Élèves et projets › Carnet de l'élève | Mes élèves |
| Contexte d'enseignement › Piste, Courses, Sons, Séquence | Je prépare (bouton Leçons) |
| Contexte d'enseignement › Barème & pénalités | J'évalue · Compétences |
| Piliers & maîtrise (et Paramétrage du cycle) | J'évalue · Compétences |
| Résultats et bilans › Synthèse, Toutes les courses, Historique | J'évalue · Résultats (bouton Bilans) |
| Résultats et bilans › Fiches PDF, export & code | Fiches PDF & tableaux : Je partage · Code, sauvegarde, partage collègue : ⚙ Paramètres |
| Tablettes élèves, Cartes de compétences | Je partage |
| Outils pour les élèves › Calculateur, Table % VMA | Ressources |
| Leçon du jour, Tests VMA, Jeux | J'anime (bouton Chrono pour la Leçon du jour) |
| Menu enseignant | ⚙ Paramètres › Plan complet (ancien menu) |

## Ce qui n'a pas changé

Les écrans eux-mêmes, les QR, les calculs, les données, l'espace élève et Mon entraînement sont identiques à la version 8.0.2.

## Les contrats (8.2.0-alpha)

Ouvrez **Les contrats › 📋 Pilotage & attendus**. Depuis Ma leçon du jour, utilisez le bouton « 🎯 Attendus » ou « 📋 Pilotage ».

### 1. Fixer vos attendus pour la course choisie

Les attendus sont exprimés en % de VMA.

- **Toute la classe**, **un groupe** ou **un élève** (bouton « ▾ Analyse » de l'élève).
- Une valeur (min = max) ou une fourchette (ex. 80 à 90), plus un objectif ou une consigne en texte libre.
- **Règle de priorité** : élève › groupe › classe › % de la série. La plus précise s'applique ; les autres ne sont pas effacées.
- « ⇉ Copier vers les autres courses » reprend les mêmes attendus pour toutes les courses de la classe.

### 2. Lire le tableau de pilotage

| Colonne | Contenu |
|---|---|
| Attendu | Ce que vous attendez, avec son niveau (élève, groupe, classe, série) |
| Projet élève | Le contrat saisi (%, plots ou temps) ou la stratégie saisie sur la tablette élève, avec sa source. Le projet initial apparaît s'il a été modifié. |
| Contrat validé | Validé, ajustement proposé ou non validé |
| Réalisé | % de VMA réellement couru, série par série |
| Régularité | Disponible avec l'enregistrement des temps de passage (prochain chantier) |
| Analyse | Une phrase descriptive et les trois écarts, en points de % de VMA |

- **Les trois écarts** : projet par rapport à l'attendu ; réalisé par rapport au projet (ou au contrat validé) ; réalisé par rapport à l'attendu. Dans la fourchette, l'écart à l'attendu vaut 0.
- **Ce n'est pas une note** : un projet différent de l'attendu peut être une adaptation voulue.
- **Tolérance** : réglable en haut du tableau ; 2,5 points par défaut.
- **Filtres** : projets manquants, dans la cible, inférieurs, supérieurs, à ajuster, validés, résultats disponibles ou manquants, accompagnement. « Accompagnement » regroupe les élèves dont le réalisé s'écarte du projet au-delà de la tolérance, et ceux pour qui un ajustement est proposé.

### 3. Valider ou ajuster

- **✓ Valider** : le projet est enregistré comme contrat validé.
- **↻ Proposer** : vous proposez une allure. Le projet de l'élève **n'est pas modifié**.
- **Appliquer** : après confirmation, le contrat de l'élève prend la valeur proposée ; son projet initial reste enregistré.

### 4. Côté élève

Après le QR de séance, l'élève voit dans **Mon projet de course** ce que vous attendez de lui : allure, vitesse, temps par plot, votre proposition éventuelle. Il ne voit que ses propres données.

## Les temps de passage (8.3.0-alpha)

### Pendant la course

Rien ne change dans votre façon de saisir : chaque appui sur un élève (plot), une soucoupe ou « +1 tour » est **horodaté automatiquement**.

Dans la Leçon du jour, choisissez l'affichage sans arrêter le chrono :

| Affichage | Ce que montre la tuile |
|---|---|
| **Essentiel** | Nom, compteur, gros bouton (comme avant) |
| **Intermédiaire** | Dernier temps de passage, temps visé pour un plot selon le projet et l'attendu, écart |
| **Expert** | Trois derniers passages, vitesse, % VMA, écarts au projet et à l'attendu, évolution de l'allure (↗ accélère, → stable, ↘ ralentit) |

### Après la course

Ouvrez **J'évalue › ⏱ Temps de passage**, ou « ⏱ Détail » dans le pilotage des contrats. Choisissez un élève. Pour chaque série, le tableau donne :

- la distance et le temps cumulé ;
- le temps intermédiaire et la vitesse ;
- le % de VMA ;
- l'écart au projet et l'écart à l'attendu (+ = en retard).

### Erreurs de saisie

| Situation | Ce qu'il faut faire |
|---|---|
| Appui en trop | Bouton **Annuler** tout de suite, ou **−1 correction**, ou **✕** dans le tableau. Le passage reste dans le journal, marqué annulé. |
| Plot oublié puis rattrapé (deux appuis au passage suivant) | Rien à faire : le segment est mesuré sur la distance réelle (« rattrapage ») |
| Double appui accidentel | Il est signalé « double appui probable » et sa distance est exclue des temps. Annulez-le pour corriger aussi le compteur. |
| Plot complètement oublié | **＋ oublié** dans le tableau ajoute le plot au compteur, sans temps |
| Saisie chrono arrêté, en pause ou après la série | Le passage compte, mais n'a pas de temps |

Aucun temps n'est jamais inventé. Comptez environ ± 0,3 s d'imprécision par appui. Les vitesses sont des moyennes par segment, pas des vitesses instantanées.

### Courses à distance

Le bouton ⏱ « tour » et l'arrivée étaient déjà horodatés. Les temps sont comptés depuis le **départ individuel** de l'élève (départs différés, vagues, All finishers), et non depuis le chrono général.
