# Rapport de tests · version 8.0.0 (5 décembre 2026)

## Méthode
- Tests automatisés dans **Google Chrome** (moteur Chromium) piloté par Playwright, en mode sans affichage, sur l'application servie par un serveur web local (`http://`) ou ouverte en fichier local.
- Formats : **smartphone 390 × 844**, **tablette portrait 768 × 1024**, **tablette paysage 1024 × 768**, **ordinateur 1440 × 900**.
- Un test n'est compté comme réussi que s'il a été réellement exécuté et vérifié. Ce qui n'a pas pu l'être figure dans la dernière partie.
- **Aucun test sur appareil réel** (iPhone, iPad, Android) : le moteur WebKit de Safari n'était pas disponible dans l'environnement de test.

## Résultats

| Domaine | Ce qui a été vérifié | Résultat |
|---|---|---|
| Syntaxe JavaScript | `node --check` sur les 4 blocs de script et `sw.js` ; accolades CSS équilibrées | ✅ |
| Erreurs d'exécution | 78 écrans (35 côté enseignant, 43 côté élève) + 7 en mode Terrain, sur les 4 formats : erreurs JavaScript, erreurs console, débordement horizontal, images cassées | ✅ 0 erreur, 0 débordement, 0 image cassée sur 4 × 85 écrans |
| Navigation enseignant | code d'accès, menu, tous les groupes et onglets (préparer, contexte, piliers, tests VMA, projet, jeux, Leçon du jour, tablettes, bilans, outils pour les élèves) | ✅ |
| Navigation élève | 45 vues élève, retours vers l'espace d'origine (accueil, En EPS, Avant, Mon entraînement, boîte à outils) | ✅ |
| Classes et élèves | création, VMA, sélection des coureurs, persistance | ✅ |
| Préparation des leçons, courses | aller-retours, balise selon la VMA, départs par élève ou équipe, légende, impression des départs (tests des versions 6.3 à 6.5 rejoués) | ✅ |
| Contrats de course | colonne de référence, recalcul après changement de VMA, détail, totaux, Tous / Aucun | ✅ |
| Tests VMA | 4 écrans (demi-Cooper, VAMEVAL, Luc Léger, Gacon) affichés ; paliers VAMEVAL calculés (8 → 8,5 → 9 → 9,5 km/h par minute, 133 m la 1re minute) | ✅ écrans · ✅ VAMEVAL · ⚠️ calculs demi-Cooper, Léger et Gacon non vérifiés un par un |
| Chronomètres scolaires | chrono de course démarré et suivi 40 s ; mode Animer : piste visible, entrée, saisie d'un plot, sortie | ✅ |
| Chronomètre personnel | démarrer, pause 100 s, reprise, phase suivante, bloc à distance validé à la main, arrêt anticipé, arrière-plan 12 min (2 phases rattrapées), redémarrage de l'application puis reprise exacte (11:58 restantes) | ✅ |
| Jeux pédagogiques | Zombie Frac' (4 commandes), Run Express (1), Kart'Endurance (1) : état modifié sans erreur ; Gare aux loups : affichage seul | ✅ · ⚠️ Gare aux loups non manipulé |
| Observations | observation d'un camarade enregistrée côté élève | ✅ |
| Évaluations | évaluation activée par l'enseignant, saisie élève (choix de l'élève, mode, niveau) enregistrée et présente dans le QR des résultats (champ `ae`) | ✅ |
| QR codes | aller-retour encodage → décodage identique pour la séance (9 QR, 6 en mode photo) et les résultats (3 QR) ; suggestions jointes ; QR de validation de carte lu par l'élève | ✅ (décodage logiciel) · ⚠️ lecture par caméra non testée |
| Sauvegardes, imports, exports | sauvegarde enseignant exportée puis restaurée ; données personnelles exportées, importées (fusion sans doublon), supprimées, effacement en deux confirmations ; données personnelles intactes après restauration de la classe | ✅ |
| Calculateurs | 20 cas : 1 km en 6:00 → 10 km/h et 6:00 min/km ; 3 km à 12 km/h → 15:00 ; 70 % de 12 → 8,4 km/h ; 400 m à 12 km/h → 2:00 ; plot de 50 m à 10 km/h → 18 s ; virgule ; texte, zéro, négatif, « 6:75 », valeurs incohérentes refusés avec message ; calculateurs enseignant identiques à la 7.6.0 | ✅ |
| Séances personnelles | moteur de règles (11 cas dont douleur / malaise → pas de séance), 432 combinaisons séance × durée × niveau : durée juste, jamais d'intensité « modérée » en version facile ou pour un débutant ; constructeur (ajout, modification, déplacement, duplication, suppression, enregistrement, copie) | ✅ |
| Carnet de bord | récupération depuis le chrono, saisie manuelle complète, modification, suppression, filtres, tableau de bord avec peu puis beaucoup de données, bilans, migration des sorties 7.3 à 7.5 | ✅ |
| Quiz et mini-BD | 11 mini-BD (4 cases chacune), quiz raté puis réussi, explications, connaissances, cartes : 1 000 km notés n'attribuent aucune carte ; déclaration ; validation par QR | ✅ |
| Passerelles | suggestions choisies par l'enseignant → paquet de séance → affichées dans En EPS, Après et Mon entraînement ; 8 boutons « J'essaie » vers le bon écran ; séance sans suggestion compatible ; carnet personnel absent du QR | ✅ |
| Lecture audio | textes envoyés à la synthèse vocale (mini-BD, exercice, leçon) | ✅ (envoi) · ⚠️ voix réelle non écoutée |
| Mode Terrain | 7 écrans élève clés sans erreur ni débordement | ✅ |
| Accessibilité | images avec texte alternatif, boutons nommés, champs nommés (102 champs de tableaux corrigés automatiquement), identifiants | ✅ · ⚠️ voir limitations (petits textes des schémas, un identifiant SVG en double) |
| Hors connexion | service worker installé (59 fichiers préchargés, aucun JPEG), puis réseau coupé : 7 espaces ouverts, illustrations chargées depuis le cache, version 8.0.0 | ✅ |
| Persistance | données de classe et carnet retrouvés après fermeture et réouverture du navigateur | ✅ |
| Mise à jour du service worker | 7.8.0 installée, puis 8.0.0 publiée : nouvelle version annoncée, cache v780 remplacé par v800, données de classe et quiz conservés | ✅ |
| Migrations | depuis 6.0.1, 6.5.0, 7.0.0, 7.5.1, 7.8.0 : nom de classe, élèves, VMA, courses et carnet personnel conservés, aucun écran en erreur | ✅ |
| Anciens navigateurs | aucune syntaxe récente non supportée (chaînage optionnel, coalescence…) ; fonctions récentes supprimées du navigateur : les remplacements prennent le relais, écrans et QR fonctionnent | ✅ (simulation) |
| Performances | ouverture 0,33 s (serveur local) ; écrans en moins de 80 ms ; mémoire JavaScript 2,2 Mo au chargement, stable en navigation (+0,3 Mo en 12 tours élève, +0,4 Mo en 11 tours enseignant) ; chrono scolaire 40 s et chrono personnel 40 s sans hausse de mémoire | ✅ |

### Poids de l'application
- `index.html` 1,86 Mo · bibliothèque QR 0,99 Mo · illustrations WebP 2,00 Mo (JPEG de secours 2,26 Mo, non préchargés).
- Téléchargé à l'installation : **≈ 5,8 Mo** (contre ≈ 7,6 Mo en 7.8.0).

## Ce qui n'a pas pu être testé
- **Appareils réels** : iPhone, iPad (notamment anciens iPad sous iOS 10 à 13), téléphones et tablettes Android, ordinateurs sous Safari ou Firefox.
- **Caméra** : lecture des QR par la caméra et par photo (le décodage est testé, pas la prise de vue).
- **Son et voix réels** : bips, annonces vocales, vibrations ; comportement écran verrouillé.
- **Installation** sur l'écran d'accueil (iOS, Android) et invite d'installation.
- **Impression** des fiches PDF et imports CSV / Pronote (non rejoués dans cette campagne).
- **Partage avec un collègue** (fusion de fichiers) : non rejoué dans cette campagne.

## Limitations restantes
1. **Safari et iOS** : quand l'écran est verrouillé ou l'application en arrière-plan, aucun son ni annonce ne peut être joué ; le chronomètre se recale au retour. Le maintien de l'écran allumé n'existe qu'à partir d'iOS 16.4 environ ; pas de vibration sur iPhone ; pas de vrai plein écran sur iPhone (l'application masque ses barres).
2. **Anciens iPad (avant iOS 14)** : les illustrations JPEG ne sont mises en cache qu'au premier affichage ; hors connexion, un espace jamais ouvert s'affiche sans images (les textes restent complets). Les biseaux et ombres de la planche BD peuvent ne pas s'afficher.
3. **Distance** : sans géolocalisation (choix pédagogique), les blocs définis par une distance se terminent par une validation manuelle.
4. **Données personnelles** : stockées sur un seul appareil, sans synchronisation ; sur une tablette partagée, l'espace personnel est commun à tous ses utilisateurs. Changement de téléphone = export puis import.
5. **Validation des cartes par QR** : le QR affiche le prénom de l'élève mais ne vérifie pas l'identité de l'appareil qui le scanne ; l'enseignant le montre à l'élève concerné.
6. **Accessibilité** : les numéros de plots et les légendes des schémas de piste et des graphiques sont en petits caractères (< 11 px) ; un identifiant de flèche SVG est présent deux fois sur l'écran Piste & plots (sans effet visible).
7. **Contenus** : les textes pédagogiques (mini-BD, quiz, échauffement, récupération, conseils, seuils d'intensité) ont été rédigés avec soin mais doivent être relus par l'équipe EPS ; les cases des mini-BD réutilisent les illustrations existantes plutôt que des dessins propres à chaque case.
8. **Premier lancement** : une connexion est nécessaire pour télécharger l'application (≈ 5,8 Mo) avant tout usage hors connexion.
