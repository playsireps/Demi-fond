# Guide de sauvegarde · version 8.0.0

L'application enregistre tout **sur l'appareil**, dans le navigateur. Il n'y a ni compte ni serveur : une sauvegarde régulière protège contre la perte d'une tablette, la réinitialisation d'un navigateur ou la désinstallation de l'application.

Deux ensembles de données sont totalement séparés :

| Données | Où | Contenu | Qui sauvegarde |
|---|---|---|---|
| **Données de classe** | tablette enseignant (et tablettes élèves pour la séance) | classes, élèves, VMA, courses, contrats, résultats, observations, évaluations, historique | l'enseignant |
| **Données personnelles** | téléphone de l'élève | carnet de bord, séances enregistrées, bilans, quiz, cartes, réglages | l'élève |

## 1. Données de classe (enseignant)
**Sauvegarder** : ⚙ Paramètres → Données et sauvegardes → **💾 Exporter une sauvegarde** (version 8.0 : Résultats et bilans → Fiches PDF, export & code). Un fichier `demi-fond_sauvegarde_AAAA-MM-JJ.json` est créé. L'application rappelle quand une sauvegarde est conseillée.
- Rythme conseillé : après chaque séance importante, et au moins une fois par semaine.
- Rangez le fichier hors de la tablette (ENT, clé USB, espace de stockage de l'établissement).

**Restaurer** : même écran → **📂 Restaurer** et choisir le fichier. Les données de classe actuelles sont **remplacées** (une confirmation est demandée). Les données personnelles de l'appareil ne sont pas touchées.

**Partager avec un collègue** : même écran → **🤝 Partager avec un collègue (co-animation)**, puis **📂 Fusionner le fichier d'un collègue** chez le collègue (les classes sont fusionnées sans écraser les siennes).

**Exports** : CSV (par course, toutes courses) et fiches PDF pour l'archivage ou le bulletin.

## 2. Données personnelles (élève)
**Sauvegarder** : Mon entraînement → Mon carnet de bord → **Mes données** → **Exporter mes données**. Un fichier `mon-carnet-demi-fond_AAAA-MM-JJ.json` est créé.

**Importer** : même écran → **Importer une sauvegarde**. Les sorties, séances, bilans, quiz et cartes du fichier sont **ajoutés** à ceux du téléphone, sans rien effacer et sans doublon. Utile pour changer de téléphone.

**Supprimer** : une sortie ou un bilan à la fois (bouton Supprimer), ou tout effacer (**Effacer toutes mes données personnelles**, deux confirmations).

Ces données ne partent jamais vers l'enseignant : elles ne figurent ni dans les QR codes, ni dans la sauvegarde de classe.

## 3. Bonnes pratiques
- Sur une tablette **partagée** par plusieurs élèves, l'espace Mon entraînement est commun à la tablette : il est conçu pour le téléphone personnel de l'élève.
- Ne videz pas les données du navigateur (cookies et données de site) sans sauvegarde préalable : cela efface l'application.
- Après une restauration, vérifiez rapidement la classe, les élèves et la dernière séance.
