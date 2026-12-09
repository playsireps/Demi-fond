# Guide de mise à jour · version 8.0.0

## 1. Avant la mise à jour
1. Sur la **tablette enseignant** : ⚙ Paramètres → Données et sauvegardes → **💾 Exporter une sauvegarde** (version 8.0 : Résultats et bilans → Fiches PDF, export & code). Gardez le fichier.
2. Demandez aux élèves qui utilisent **Mon entraînement** sur leur téléphone d'exporter leurs données : Mon carnet de bord → Mes données → **Exporter mes données** (facultatif : la mise à jour les conserve, mais une copie est prudente).

## 2. Publier la version sur GitHub Pages
1. Décompressez le fichier ZIP : vous obtenez le dossier `demi-fond-pwa`.
2. Dans le dépôt GitHub (par exemple `playsireps/Demi-fond`), remplacez **tout le contenu** par celui du dossier : `index.html`, `sw.js`, `version.json`, `manifest.webmanifest`, `README.md`, `CHANGELOG.md`, `.nojekyll` et les dossiers `img/`, `icons/`, `lib/`, `docs/`.
   - Gardez la même structure : `img/`, `icons/` et `lib/` doivent rester des dossiers.
   - Supprimez les fichiers d'images qui ne figurent plus dans le dossier, s'il y en a.
3. Validez (« commit ») sur la branche publiée (souvent `main`). GitHub Pages republie en 1 à 2 minutes.
4. Vérifiez en ouvrant l'adresse du site : le badge en bas à gauche doit afficher **Version 8.0.0**.

Autres hébergements (serveur de l'établissement, La Forge, Netlify) : déposez le contenu du dossier tel quel, en **https** (obligatoire pour l'installation et le hors-connexion).

## 3. Mise à jour sur les appareils
- À l'ouverture suivante, avec une connexion, l'application détecte la nouvelle version (fichier `version.json`) et propose de l'installer. Acceptez, ou fermez puis rouvrez l'application.
- Si rien n'apparaît : ouvrez l'application connectée, attendez quelques secondes, fermez-la complètement puis rouvrez-la.
- Vérifiez le badge **Version 8.0.0**.
- Faites cette mise à jour **avant** une séance sans connexion : l'appareil doit avoir ouvert la nouvelle version une fois en ligne pour la garder hors connexion.

## 4. Ce qui est conservé
- Toutes les données de classe (classes, élèves, VMA, courses, contrats, résultats, historique, évaluations) : testé depuis les versions 6.0.1, 6.5.0, 7.0.0, 7.5.1 et 7.8.0.
- Les données personnelles des élèves (carnet, séances, bilans, quiz, cartes) : stockage séparé, migré automatiquement sans perte.

## 5. Compatibilité entre versions
- Une tablette élève en 7.x peut lire un QR de séance créé en 8.0 : les suggestions facultatives sont simplement ignorées.
- Une tablette élève en 8.0 lit les QR de séance des versions précédentes.
- Il est conseillé que toutes les tablettes d'une classe aient la même version.

## 6. En cas de problème
- Page blanche ou ancienne version persistante : fermez l'application, rouvrez-la connectée ; en dernier recours, supprimez l'application de l'écran d'accueil et réinstallez-la (les données de classe doivent alors être restaurées depuis la sauvegarde .json).
- Anciens iPad (avant iOS 14) : les illustrations s'affichent au format JPEG, mis en cache au premier affichage ; ouvrez chaque espace une fois avec une connexion.
