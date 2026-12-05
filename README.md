# CA1 Demi-fond – N'EPS numérique

Version 7.1.0 (5 décembre 2026) : nouvel accueil élève en planche de BD
- Bandeau illustré : N'EPS numérique, titre Demi-fond, bulle « À toi de jouer ! », signature « J'apprends en EPS, je bouge pour la vie. »
- Deux grandes cases biseautées côte à côte : En EPS (bleu, ouvre le parcours EPS inchangé) et Mon entraînement (vert et orange, ouvre l'espace personnel).
- Entrée secondaire Ma boîte à outils, en bandeau sous les cases.
- Textes en HTML par-dessus les images ; cases empilées sur téléphone, côte à côte sur tablette portrait et paysage.
- Mode Terrain : mêmes entrées, sans images ni effets.

Version 7.0.0 (4 décembre 2026) : « J'apprends en EPS, je m'entraîne pour moi, je bouge pour la vie »
- Accueil élève en trois entrées illustrées : En EPS (leçon du jour, avant, pendant, après), Mon entraînement, Ma boîte à outils.
- Après le scan d'une séance, l'élève arrive directement dans « En EPS ».
- Données personnelles stockées à part (clé demifond-eps-perso) : jamais dans les QR, les sauvegardes de classe ni le partage avec un collègue. Sauvegarde, restauration et effacement propres à l'élève.
- Direction artistique « BD sportive » (contours épais, lignes de vitesse, trame, titres italiques) ; le mode Terrain reste sobre et sans images.
- Illustrations provisoires dans img/ (WebP + JPEG pour les anciens iPad), mises en cache hors connexion.
- Les contenus de Mon entraînement et les nouveaux outils sont annoncés « Bientôt » : ils arrivent aux étapes suivantes.

Version 6.5.0 (4 décembre 2026) :
- Liste et tuiles : mêmes boutons (+1 tour, +1 plot, +½ soucoupe en option, balise, pénalités).
- Légende des icônes et des couleurs (bouton « ⓘ Légende » dans la Leçon du jour et en mode Animer).
- Mode plein écran (Animer) possible aussi sur les tablettes élèves.
- Carnet de l'élève : VMA et date de naissance en plus de la FC de repos ; ces valeurs reviennent à l'enseignant (fiches vides complétées automatiquement, bouton ↻ pour reprendre les autres).
- Piste & plots → Départs et balises : plot de départ commun, par équipe ou par élève, réglé par glisser-déposer ou en touchant l'équipe puis le plot ; positions sur la piste décalées en conséquence (aussi sur les tablettes élèves) ; plot de la balise calculé d'après la VMA ; impression du schéma et du tableau.

Version 6.4.0 (3 décembre 2026) :
- Classes & élèves : boutons « Tous » et « Aucun » pour choisir les élèves qui courent.
- Contrats des élèves : colonne « Référence » (plots ou % de VMA pour toutes les séries, icône ⇉), détail par série sur demande (« ✎ Détailler »), total en fin de ligne ; quand une VMA change, recalcul des plots proposé (↻).
- Menu enseignant sans numéros ; nouveau groupe « Partager avec les élèves » : Tablettes élèves et Outils pour les élèves (calculateur d'allure, table % VMA), consultables sur les tablettes élèves sans pouvoir les modifier.
- Le schéma de la piste ou du couloir reste visible en permanence, pour l'enseignant et pour l'élève.

Version 6.3.0 (3 décembre 2026) :
- « Série » remplace « période » partout ; le projet de l'élève ne se règle plus dans la course (Élèves et projets → Projet de l'élève).
- Mode Animer figé : pas de zoom ni de défilement de la page, seules les tuiles et la liste réagissent.
- Tests VMA en paysage : en-tête allégé, chrono collé en haut, réglages repliés une fois le test lancé.
- Passage de balise : signal sonore réglable dans chaque course au temps ; observation ⏩ en avance / ⏪ en retard sous chaque tuile, pénalité obligatoire aux points réglables (Barème & pénalités).
- Course en aller-retours : même temps pour tous, distance de couloir par groupe, répartition automatique d'après la VMA.
- Carnet de l'élève (Élèves et projets → Carnet de l'élève) : FC de repos et d'échauffement, FCE de Karvonen, FCE visée par course, saisie par série (balise, FC), réussite en couleur selon des seuils réglables, grilles de ressentis, analyse et justification, bilan de fin de leçon ; moment du bilan et niveau d'aide réglables ; carnets reçus avec les saisies.
- Vieilles tablettes : « Mode photo » sous les QR (un QR à la fois, plus gros, moins de QR), lecture de plusieurs photos d'un coup, décompression intégrée.

Version 6.2.1 : le numéro de version et la signature ne passent plus sur le contenu (place réservée en bas de page). Publication officielle sur https://playsireps.github.io/Demi-fond/.

Version 6.2.0 : extension du design Sport Performance au parcours élève et aux composants partagés. Mode Terrain conservé.

Version 6.1.0 : Sport Performance. Refonte CSS sans modification des calculs ni du stockage.

Version 6.0.1 (2 décembre 2026) : en mode Animer, la barre du haut s'efface et le panneau chrono s'affine pour agrandir les tuiles ; croix de fermeture des fenêtres sans rond.

Version 6.0 (2 décembre 2026) : nouvelle apparence « Clair et sportif » (bordures fines, plus d'air, tailles homogènes) ; le bouton ◐ passe en fort contraste « Terrain » (noir, blanc, jaune, bordures épaisses) ; tuiles avec une colonne +1 tour, +1 plot et +½ soucoupe (en option, réglable dans 👁 Compteurs) au-dessus des pénalités.

Version 5.9 (2 décembre 2026) : l'application signale une nouvelle version et propose de l'installer (bandeau, et « Rechercher une mise à jour » dans Aide). Accueil élève : déroulé complet de la leçon du jour avec les piliers ciblés, cases Avant, Pendant et Après qui s'ouvrent au toucher.

**Publier une mise à jour** : déposez tous les fichiers du dossier, y compris `version.json`. Le numéro inscrit dans `version.json` doit être celui de la nouvelle version : c'est lui que les tablettes comparent à leur version installée.

Version 5.8 (2 décembre 2026) : nouveau menu enseignant (1 Élèves et projets, 2 Contexte d'enseignement, 3 Piliers & maîtrise, 4 Leçon du jour, puis Tests VMA, Jeux, Résultats et bilans, Tablettes élèves), forme du jour en bouton dans les contrats, « même % partout », bouton « +1 tour » sur les tuiles et options d'affichage corrigées, outils du mode Animer réduits sous la piste, temps des tests affiché sur le chrono, piste du demi-Cooper d'après les tours et les plots, croix de fermeture sur toutes les fenêtres, partage d'une classe avec un collègue (fusion dans les deux sens), panneau chrono réductible, tutoriel d'installation à la première ouverture (et dans Aide).

Version 5.7 (2 décembre 2026) : accueil élève en trois temps (avant, pendant, après la course), « Ce que j'apprends aujourd'hui » avec les contenus d'enseignement des piliers de la séance et lecture à voix haute, contenus rappelés dans les grilles d'auto et de co-évaluation, bouton Aa de lecture facilitée. Les contenus partent vers les tablettes élèves avec le QR de la séance.

Version 5.6.1 (2 décembre 2026) : mode Animer revu (seule la course en cours, tuiles sur tout l'écran, +1 / −1 et périodes sous la piste), piste affichée seulement en mode Animer côté enseignant, initiales des prénoms dans la signature, bouton « À propos » dans le menu enseignant, réglages d'affichage corrigés.

Version 5.6 (2 décembre 2026) : mode Animer dans la Leçon du jour (vérification avant de commencer, écran sans réglages), bouton ◐ fort contraste, longues aides repliées derrière « ⓘ Aide » (option dans « À propos »), affiches A4 avec les contenus rangés par pilier, texte du cahier de texte à rubriques au choix.

Version 5.5 (2 décembre 2026) : modèles de course (Préparer → Courses & périodes), contenus d'enseignement « Je + verbe + pour + enjeu » pour chaque pilier (Cycle & piliers), affiches A4 à plastifier et texte pour le cahier de texte pour chaque séance (Séquence).

Version 5.4.1 (2 décembre 2026) : « Leçon du jour », écran « À propos » (touchez le numéro de version), code personnel demandé au premier accès avec le pavé numérique, date de la dernière sauvegarde et rappel. Fenêtres et pavé du code corrigés pour les anciens iPad.

PWA de suivi du demi-fond en EPS : chrono, saisie des plots, contrats d'allure, VMA, observations (marche, arrêt, changement de rythme), synthèse, classements et fiches PDF.
Emilie BIDAULT, Romain CHAUVIRE et Quentin DELISLE. Interface reprise du modèle N'EPS numérique (Biathlon 5 s).

## Mise en ligne
L'installation et le mode hors connexion demandent une adresse **https**.

- **La Forge (GitLab Pages)** : déposez ce dossier à la racine d'un dépôt. Le fichier `.gitlab-ci.yml` publie le site automatiquement à chaque envoi sur la branche principale. Adresse : `https://VOTRE-IDENTIFIANT.forge.apps.education.fr/NOM-DU-PROJET/`.
- **Netlify Drop** (sans compte forge) : glissez le dossier sur https://app.netlify.com/drop.
- **GitHub Pages** ou serveur de l'établissement en https : déposez le dossier tel quel.

Installation :
- **iPad** : Safari → Partager → « Sur l'écran d'accueil ».
- **Android** : Chrome → bouton « 📲 Installer » de la barre bleue, ou menu ⋮ → « Installer l'application ».

Ouvrez l'application une première fois avec une connexion. Elle fonctionne ensuite hors-ligne, et les données restent sur chaque appareil.

## Rôle de chaque tablette
Au premier lancement : « Cette tablette est… » **Tablette enseignant** ou **Tablette élève**.

- L'**espace enseignant** est protégé par un code : **0000** au premier accès, puis l'application demande aussitôt un code personnel (modifiable ensuite dans Résultats et bilans → Fiches PDF, export & code).
- Le bouton 🔒 verrouille l'espace enseignant.
- Une tablette enseignant peut passer en tablette élève, et inversement avec le code.

## Déroulement d'une séance avec des tablettes élèves
1. **Enseignant** : préparer la classe, les courses et les contrats.
2. Enseignant : Tablettes élèves → **📲 QR de la séance**, pour **toute la classe** ou pour **une équipe**.
3. **Chaque tablette élève** : 📷 **Scanner la séance**. Si le QR est pour toute la classe, la tablette choisit ensuite son groupe (🎽 équipe ou toute la classe).
4. Les élèves observateurs saisissent les plots, les soucoupes et les observations M / A / R. Chaque tablette peut lancer son propre chrono.
5. Fin de course : chaque tablette élève → **📤 Envoyer mes saisies (QR)**. L'enseignant → **📥 Récupérer les saisies** et scanne les tablettes l'une après l'autre.
6. La fusion se fait période par période : une période vide sur une tablette ne remplace pas une saisie déjà présente.

Conseils de lecture : QR à 30–40 cm, luminosité de l'écran au maximum. Les QR défilent seuls ; touchez un numéro pour en afficher un précis.
En secours : « 📷 Photo du QR » (appareil photo de la tablette), ou « 📤 Partager en fichier » (AirDrop, Partage à proximité) puis « 📂 Importer un fichier ».

## Parcours enseignant
L'espace enseignant est organisé en 8 étapes (avant la version 5.8 ; voir l'en-tête pour la nouvelle organisation) :
1. **Préparer le cycle** : piste en anneau ou couloir aller-retour, classes et élèves (import CSV / Pronote, équipes équilibrées), piste et plots (longueur, espacement, soucoupes, emplacement du départ), courses et périodes, barème et pénalités, signaux sonores.
2. **Projet de course** : tests VMA (demi-Cooper, VAMEVAL, « Bats tes perfs »), forme du jour (−10 %), VMA, contrats des élèves (choisis en % de VMA ou en plots, ou imposés), calculateur d'allure, table % VMA.
3. **Tablettes élèves** : QR de la séance (classe ou équipe), récupération des saisies.
4. **Leçon du jour** : chrono avec départ 3-2-1-top, corne aux changements de période, une tuile par élève (+1 plot, ½ soucoupe, M / A / R), piste avec la position de chaque élève.
5. **Jeux** : « La Horde » (fractionnés courts et longs), « Gare aux loups » (cartes, leçons, plots, animation Nuit / Jour, vote, grilles), jeu de relais « Run Express » (carte de France ou du monde), Kart'Endurance (jeu de cartes : bibliothèque, leçons, écuries, pièces, classements, cartes à imprimer), abandons.
6. **Piliers & maîtrise** : observations des élèves et comparaison avec l'enseignant, positionnement des élèves sur 4 degrés (respiration, attitude de course, foulées, allure…), après chaque course ou en fin de séance, et suivi du cycle.
7. **Résultats et bilans** : synthèse par course, toutes les courses, historique, fiches PDF (A4), CSV, sauvegarde et restauration, code enseignant.
8. **Évaluation de fin de cycle** : grille personnalisable, note de chaque élève, appréciation proposée et modifiable, fiches A4 recto-verso pour les familles.

Le panneau chrono reste visible sur tous les écrans. Côté enseignant, la piste s'affiche en mode Animer (Leçon du jour → 🎯 Animer).

## Deux types de course
- **⏱ Durée fixe** (on compte les plots) : par exemple 6 min, ou 3 × 3 min avec récupération. Le contrat se compte en plots.
- **📏 Distance fixe** (on chronomètre) : par exemple 800 m, ou 3 × 500 m avec récupération. Chaque élève a son propre chrono :
  - départ **commun**, **différé** (un élève toutes les X s, dans l'ordre alphabétique, de VMA ou tiré au sort), **par vagues d'équipes** ou **All finishers** (arrivée tous ensemble : les plus lents partent les premiers ; ordre des départs affiché et annoncé avant le top, file d'attente sur le schéma, ordre et temps d'arrivée sous la piste) ;
  - toucher la tuile = arrivée · ⏱ = temps de passage au tour (régularité) · ✎ = saisir ou corriger un temps ;
  - en fractionné, la récupération démarre à l'arrivée de l'élève et il repart seul (coup de sifflet et prénom annoncé) ;
  - temps visé calculé depuis la VMA ou choisi par l'élève (min:s), avec temps au tour et aux 100 m ;
  - vert / orange / rouge selon l'écart au temps visé (±3 % / ±6 % par défaut), points de vitesse (par km/h), classement au temps ou aux points.

## Sons
- Changement de période : corne de brume, coup de sifflet, annonce « Changement de période », ou annonce du temps (« Période 2 sur 3. Temps écoulé : 4 minutes »).
- Fin de course : 3 coups de corne, 3 coups de sifflet, ou « Fin de course, bravo ! ».
- En option : compte à rebours 3-2-1-top (avec voix), annonce de chaque minute, appel des départs différés.
- Les annonces utilisent la voix française de la tablette. Si aucune voix n'est disponible, le sifflet ou la corne les remplace.

## Mesure et points
- 1 plot = l'espacement choisi (50 m par défaut). 1 soucoupe = ½ plot.
- Dès que la distance atteint la longueur de la piste, les tours s'affichent.
- Contrat : vert = atteint, orange = à 1 plot près, rouge = plus d'un plot d'écart.
- Points : distance (par plot ou par paliers), contrat, bonus « tout vert », pénalités M / A / R, bonus de l'enseignant. Tout est réglable.

## Données
Tout est enregistré sur l'appareil, rien n'est envoyé sur internet.
Pour changer de tablette ou garder une copie : **Résultats et bilans → 📄 Fiches PDF & export → 💾 Exporter une sauvegarde**, puis **📂 Restaurer une sauvegarde…** sur l'autre appareil.

## Mise à jour
Remplacez les fichiers, puis changez `VERSION` dans `sw.js` (par exemple `demi-fond-v24`) pour forcer le rechargement sur les tablettes. Les données sont conservées.

## Crédits
Certaines idées pédagogiques (tests VMA, Bats tes perfs, fractionnés, course d'équipe, pelotons et jokers, évaluation 3 × 500 m) s'inspirent de l'application « Demi-fond N'EPS » de Quentin Delisle.
