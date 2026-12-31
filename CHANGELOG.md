# Journal des modifications · Demi-fond – N'EPS numérique

Du plus récent au plus ancien. Les versions 5.x à 6.x concernent surtout le mode enseignant ; les versions 7.x à 8.0 créent l'espace élève en trois entrées.

Version 8.15.5-alpha (31 décembre 2026) : expérimentale · date de la leçon
- La date écrite sur les impressions, les fichiers et l'historique est toujours celle de la leçon concernée, et l'enseignant peut la corriger.

Version 8.15.4-alpha (30 décembre 2026) : expérimentale · tests VMA
- L'onglet « Demi-Cooper » ne reste plus sélectionné quand un autre test (VAMEVAL, Luc Léger, Gacon 45/15) est ouvert.

Version 8.15.3-alpha (19 décembre 2026) : expérimentale · distance du passage de balise
- Passage de balise : distance réalisée = distance prévue par minute à l'allure visée de l'élève (projet, sinon attendu, sinon % de la série, forme du jour comprise) × durée de chaque série ; une série avec un arrêt ne compte pas. Distance, km/h et m/min dans la synthèse de la course ; distance totale et vitesse moyenne de la séance de nouveau calculées dans « Toutes les courses » ; fiche PDF : « Distance réalisée » et « Vitesse moyenne » (m/min, % VMA), colonnes Distance et Allure dans le tableau série par série.

Version 8.15.2-alpha (19 décembre 2026) : expérimentale · fiches datées du jour du cours
- Fiches bilans (PDF) et tableaux CSV : la date est celle du cours (jour où le chrono de la course a été lancé), et non la date du jour. Le nom du fichier porte cette date. Si les courses ont été courues des jours différents, la fiche prend le plus récent et indique la date à côté du nom des autres courses. Pour les courses déjà enregistrées : jour du dernier départ du chrono.

Version 8.15.1-alpha (19 décembre 2026) : expérimentale · bilan du passage de balise
- Points : une série validée (passage à l'heure à chaque signal, sans arrêt) rapporte les points réglés dans ⚙ Barème (« Chaque série validée rapporte… », 1 point par défaut). Les points perdus (séries non validées) s'affichent sous le total, dans la synthèse de la course, dans « Toutes les courses » et sur la fiche PDF. Option : retirer aussi des points par avance ou retard (désactivée par défaut).
- Contrats : vert = série validée, orange = une seule avance ou un seul retard, rouge = plusieurs écarts ou un arrêt. Ils comptent dans la colonne Contrats et sur la fiche.
- Ni distance totale ni vitesse moyenne pour ces courses : « Toutes les courses » indique « passage de balise : ni distance ni vitesse » quand l'élève n'a couru que des balises, et la distance des autres courses ne mélange plus les balises.
- Fiche PDF : cadres « Balises validées » et « Écarts » (avances / retards / arrêts) à la place de la distance et de la vitesse ; tableau série par série (passage aux balises, contrat, points, observations) ; pas de graphique de plots ni de piste pour une course de balise ; « Points des balises validées » dans le détail des points.

Version 8.15.0-alpha (15 décembre 2026) : expérimentale · tableau des élèves allégé
- Une seule colonne figée « Élève » : prénom et initiale du nom (« Léo A. »), le nom complet en info-bulle. Les colonnes Nom et Prénom modifiables reviennent en mode relecture, ou tant qu'un élève n'a pas de nom ou de prénom (élève ajouté).
- « ✔ Appel fait » (en tête de la colonne Présence) réduit Présence et Court à une petite colonne « Appel ✔ » (✓ présent, A absent, I inapte ; 🏃 court) ; « ✏️ Modifier » la rouvre. L'appel fait est mémorisé pour la classe et le jour.
- Saisie colonne par colonne : « Régler » (Réglages des élèves) n'affiche que Élève, l'appel et la colonne réglée : Présences (« Faire l'appel »), VMA (nouvelle ligne avec le nombre de VMA manquantes), Attendus (avec la forme du jour), Informations élèves, Groupes & équipes, Évaluation, Projet de l'élève. Un bandeau « Affichage : … seulement · ▦ Tout afficher » permet de revenir à toutes les colonnes.

Version 8.14.3-alpha (15 décembre 2026) : expérimentale · courses bien séparées dans la fiche de résultats
- Fiche de résultats élève (PDF), graphique en bâtons : les séries de chaque course forment un groupe ; l'écart entre deux courses est plus grand qu'entre deux séries, un trait vertical les sépare, et le nom de la course est écrit sous son groupe, souligné de sa couleur (la même que sur la piste). Les étiquettes redeviennent courtes (S1, S2, F1…).

Version 8.14.2-alpha (14 décembre 2026) : expérimentale · accueil allégé
- Accueil enseignant : les cartes des univers pédagogiques et le bouton « ⚙ Réglages » du bas sont retirés. Restent « 🏫 Ma classe », « ⌂ Ma leçon du jour » (avec ce qui manque pour animer) et le QR de l'application. Tous les réglages : bouton « ⚙ Réglages » de la barre du haut.

Version 8.14.1-alpha (14 décembre 2026) : expérimentale · réglages des tuiles dans le Chrono
- Chrono (hors mode Animer), sous l'exemple de tuile : « 🏅 Barème, pénalités et options des tuiles », repliable. Il regroupe les options de la course pendant la course (position sur la piste, soucoupes, FCE visée) et le système de points complet (points de distance, contrat, réussite d'une série, courses sur distance, balise, pénalités, classement par équipe). Toute modification reste sur le Chrono et met l'exemple à jour aussitôt ; ce sont les mêmes réglages que ⚙ Réglages › Barème & pénalités.

Version 8.14.0-alpha (14 décembre 2026) : expérimentale · leçon du jour sans doublon, Chrono et Animer
- Leçons : les réglages sont intégrés à la carte de la leçon. Chaque contenu (échauffement, course, test, jeu…) a sa ligne avec « Régler » (qui ouvre le bon réglage, sur la bonne course) et « ✕ » ; Attentes de l'enseignant, Projet de l'élève, Évaluation et Piste & plots suivent, en bas de la même carte. Le cadre « Réglages de la leçon » séparé disparaît.
- Chrono hors mode Animer (chrono arrêté) : barre des courses, bouton Animer et panneau Leçon du jour en tête, réglages de la course, puis « 👁 Exemple pour un élève » (tuile d'un élève au choix) et « 🎯 Animer la course ». Les tuiles de toute la classe s'affichent en mode Animer, ou dès que la course est en cours ou en pause.
- « Démarrer » (ou « Reprendre ») ouvre directement le mode Animer.
- Mode Animer : la barre des courses reste visible dans le bandeau (une ligne qui défile).
- Mode Animer sur téléphone : chronomètre compact (temps, phase, boutons), piste et légende masquées, outils de saisie (+1/−1, niveau, séries) derrière « 🛠 Saisie », bandeau de la leçon replié sur une ligne (toucher pour déplier), « ✕ Quitter » raccourci : les tuiles gagnent la place.

Version 8.13.0-alpha (14 décembre 2026) : expérimentale · accueil simplifié, carnet dans « Je me prépare », entraînement seul
- Barre du haut : onglets espacés par des marges (l'espacement « gap » des boîtes flexibles n'existe pas sur iOS 12).
- Version et auteurs affichés seulement sur les pages d'accueil (enseignant et élève), fixés dans le coin.
- Zoom et dézoom bloqués sur tous les écrans (pincement, double appui). La taille du texte reste réglable dans ⚙ Réglages.
- Pavé du code enseignant : centré à l'écran (vérifié sur 4 formats, défilement compris).
- Accueil enseignant : « 🏫 Ma classe » et « ⌂ Ma leçon du jour ». La leçon du jour liste ce qui manque pour animer (pas de leçon datée, leçon vide, aucun présent ou partant, VMA manquantes), avec un bouton vers le réglage, puis « ⏱ Animer la leçon ». Onglets Avant/Pendant/Après/Élèves/Carnet et lignes de validation retirés ; univers pédagogiques conservés (à retravailler).
- Mode élève : bouton « 📓 Mon carnet » et partie « Ma tablette » retirés.
- Leçon du jour (élève) : « Ce que j'apprends » n'apparaît que si l'enseignant a choisi les piliers de la leçon.
- Je me prépare : le carnet s'affiche sous le titre. Entraînement entièrement imposé : écran complété, en lecture. En partie : l'élève voit ce qu'il doit remplir (« À remplir par toi »), valide sa préparation, puis la relit (mode relecture, « Modifier » pour changer). La présentation générale de la leçon n'apparaît qu'après validation, avec « 📤 Envoyer ma préparation à mon enseignant ». Élève inapte : accès à son carnet depuis cette page.
- Pendant : « Je cours » reçoit les fréquences cardiaques et les ressentis par série ; « Je m'entraîne seul » (seulement si l'élève prépare ses courses) suit son plan (échauffement, séries, récupérations) avec signaux sonores et note ses temps (série en distance, « Je suis arrivé ») ou ses distances (série en durée), envoyés avec le carnet.
- Après : le bilan du carnet est dans « Mes apprentissages ».
- Réglages pédagogiques : liens vers Élèves, Attentes de l'enseignant et Projet de l'élève.
- Traduction anglaise des nouveaux écrans élèves.

Version 8.12.1-alpha (13 décembre 2026) : expérimentale · projet de l'élève à activer
- Le suivi individualisé revient sur la page « 🎯 Attentes de l'enseignant ».
- Projet de l'élève : la ligne de la leçon du jour porte un interrupteur Activé/Désactivé (contrat choisi par l'élève ou imposé par l'enseignant) ; « Régler » n'apparaît qu'une fois activé. Désactivé, la page Projet de l'élève l'explique et propose « Activer le projet de l'élève ».

Version 8.12.0-alpha (13 décembre 2026) : expérimentale · retour à la page précédente, deux pages pour les contrats
- Retour : le bouton en haut de chaque page enseignant ramène à la page d'où l'on vient et la nomme (« ← Leçon du jour », « ← Projet de l'élève »…), au lieu de l'Accueil. On peut remonter plusieurs pages ; revenir à l'Accueil remet l'historique à zéro. « ← Retour à la leçon » en double est supprimé.
- Contrats séparé en deux pages, chacune avec sa ligne dans la leçon du jour :
  « 🎯 Attentes de l'enseignant » (qui décide quoi, forme du jour, attendus en % de VMA pour la classe, les groupes ou un élève, validation des attendus) ;
  « 🗒 Projet de l'élève » (projet choisi par l'élève, détail série par série, validation, suivi individualisé).
- Le titre de « Je prépare la leçon » nomme la page ouverte. Les liens du cockpit vers les projets mènent à la nouvelle page.

Version 8.11.0-alpha (13 décembre 2026) : expérimentale · réglages en lignes, classe en grand
- Élèves : la console devient « ⚙ Réglages des élèves », une ligne par élément (présences, attendus, informations, groupes et équipes, auto-évaluation et observation, projet de l'élève, mode relecture), avec son état, l'interrupteur Activé/Désactivé et « Régler », qui déplie le réglage détaillé sur place. « Faire l'appel » mène au tableau.
- Carnet : « ⚙ Réglages du carnet » en tête de page, une ligne par élément clé (entraînement imposé ou libre, avant le cours, à la fin du cours, élève inapte, aperçu) ; « Régler » mène à la partie concernée.
- Je prépare la leçon : plus de barre d'onglets. Chaque réglage s'ouvre depuis sa ligne dans la leçon du jour ; un bouton « ← Retour à la leçon » ramène au récapitulatif. Une barre d'onglets réduite à un seul onglet n'est plus affichée.
- Classe : affichée en grand dans tous les menus, avec « ⌂ Changer de classe » qui ramène à l'Accueil. Le choix de la classe et sa gestion (créer, importer un CSV, renommer, supprimer, reprendre les réglages, classe de démonstration) se font à l'Accueil, dans « 🏫 Ma classe ».
- Données inchangées.

Version 8.10.1-alpha (12 décembre 2026) : expérimentale · échauffement guidé dans le Chrono
- Chrono : une tuile « 🔥 Échauffement » précède les courses quand la leçon du jour comporte un échauffement (ou, sans leçon prévue, le premier échauffement enregistré). Elle est aussi accessible depuis le programme de la leçon.
- Minuteur guidé exercice par exercice : nom, consigne, temps restant, exercice suivant, barre de progression ; Démarrer/Pause, Précédent, Exercice suivant, Remise à zéro. Bips sur les 3 dernières secondes, signal au changement d'exercice et corne à la fin, puis lien vers la première course de la leçon.
- Échauffement « au choix de l'élève » : minuteur de la durée totale, chaque élève suivant le sien sur sa tablette.
- Aucun résultat d'élève enregistré ; les données de course et les synthèses ne changent pas. Indisponible pendant qu'une course est chronométrée.

Version 8.10.0-alpha (12 décembre 2026) : expérimentale · réorganisation autour de la leçon du jour
- Mes élèves : la présentation des classes disparaît. Créer, importer, renommer, supprimer une classe et copier des réglages se font depuis la console. Nom et prénom restent visibles pendant le défilement horizontal. Le bouton « 👁 Mode relecture » affiche toutes les colonnes, modifiables directement. Le carnet de l'élève quitte Mes élèves : il a son propre onglet « 📓 Carnet ».
- Leçons : l'onglet ouvre la leçon du jour (contenus, piliers, échauffement, courses & séries, contrats, évaluation, piste). Si aucune leçon n'est prévue aujourd'hui, « ＋ Préparer la leçon du jour » en crée une. La séquence devient une option en fin de préparation : « 💾 Enregistrer dans la séquence » à la position choisie ; « Voir toute la séquence » reste accessible. L'onglet Courses n'affiche que les courses de la leçon, avec « Toutes les courses » si besoin.
- Chrono : un panneau « Leçon du jour » rappelle l'échauffement, les courses, jeux et tests, et les piliers évalués (déjà transmis aux élèves par le QR). En mode Animer, l'enseignant choisit d'afficher le programme, les piliers ou les deux.
- Carnet : deux parties, « 📤 Avant le cours » (ce qui part sur les tablettes) et « 📥 À la fin du cours » (ce qui est récupéré), puis l'aperçu tablette.
- Accueil et ⚙ Réglages : les univers suivent la nouvelle organisation. Données, résultats anciens et synthèses inchangés ; chaque synthèse de course correspond toujours au type d'élément de la leçon (balise, plots, temps).

Version 8.9.2-alpha (11 décembre 2026) : expérimentale · passage de balise
- Tuiles du passage de balise adaptées au nombre d'élèves : trois tailles choisies selon la place disponible (grande, moyenne, compacte). En mode Animer, toute la classe tient à l'écran (30 élèves sur une tablette de 1024 × 768) ; en mode normal, la taille se calcule sur la hauteur de l'écran. En taille compacte, le prénom et la distance sont sur une ligne et les touches plus petites ; le prénom reste toujours visible.
- Résultats d'une course en passage de balise (Bilans › Synthèse de la course) :
  - en tête : balises réussies (% et nombre de passages à l'heure), avances, retards, arrêts ;
  - tableau par élève : une case par signal (✓ réussie, ⏩ en avance, ⏪ en retard, 🛑 arrêt, – pas encore passé), balises réussies sur signaux passés, avances, retards, arrêts, pénalités, bonus manuel, total ; tri par points, par nom ou par balises réussies ;
  - une balise est réussie quand l'élève passe à l'heure : ni en avance, ni en retard, sans arrêt ;
  - l'export CSV et « Copier le tableau » reprennent ces colonnes.
- Toutes les courses et Données des élèves : pour une course de balise, « ✅ réussies / signaux · ⏩ · ⏪ · 🛑 » à la place de la distance ; une course de balise saisie seulement avec des avances, retards ou pénalités compte comme courue et peut être enregistrée dans l'historique ; elle ne fausse plus la vitesse moyenne.
- Les messages parlent de « ⚙ Réglages » (et non plus « ⚙ Paramètres »).

Version 8.9.1-alpha (11 décembre 2026) : expérimentale · tuiles du passage de balise
- Correctif d'affichage : les tuiles du passage de balise se chevauchaient et le prénom était caché (taille calculée pour les tuiles de plots). Elles ont maintenant leur propre taille, en mode normal, en mode Animer et sur téléphone ; s'il y a beaucoup d'élèves, la page défile.
- Contenu de la tuile :
  - le prénom de l'élève (avec l'initiale du nom seulement si deux élèves ont le même prénom) ;
  - la distance en mètres à parcourir à chaque signal, selon le projet de course de l'élève (forme du jour comprise) ; sans projet, selon l'attendu de l'enseignant, sinon selon le % de la série ; le rappel dit lequel (« projet », « attendu », « série ») et la durée du signal ;
  - seulement les touches ⏩ en avance, ⏪ en retard et les pénalités (🚶 marche, 🛑 arrêt, 〰️ changement de rythme) ; le nombre d'avances et de retards s'affiche sur la touche.
- Retirés de la tuile : compteurs en double, numéro de série, totaux et aller-retour.

Version 8.9.0-alpha (11 décembre 2026) : expérimentale · outils des élèves, carnet préparé par l'élève, réglages
- Boîte à outils des élèves simplifiée : 6 familles (Calculer, Chronométrer, Mon cœur et mon effort, Mes séances personnelles, Fiches pratiques, Comprendre en jouant), chacune avec une phrase « pour… ». Les quatre calculateurs sont réunis en un outil, de même que minuteur, intervalles et signaux. Chaque outil dit à quoi il sert. L'enseignant peut toujours retirer chaque partie (Réglages › Affichage & accessibilité).
- Nouvel outil 🏃 Ma vitesse : l'élève rentre la distance (raccourcis 50 à 1 000 m), touche Départ puis Arrivée ; l'outil donne la vitesse (km/h et m/s), l'allure (min/km) et le % de VMA si la VMA est connue. Les dernières mesures sont gardées.
- Nouvel outil ❤️ Ma fréquence cardiaque :
  - FC au repos : comment la mesurer (position, où poser les doigts, durée, moment), comptage guidé par un minuteur de 15 ou 30 s, comptage en tapant à chaque battement, et mesure par la caméra avec le doigt sur l'objectif (flash allumé quand l'appareil le permet : Android ; sur iPhone et iPad, face à une lumière). La mesure par caméra est marquée « indicative » et n'est pas un appareil médical ;
  - FC max : 208 − 0,7 × âge, ou valeur saisie ;
  - FCE : tableau des fréquences à viser pour les pourcentages choisis (50 à 95 %), avec le nombre de battements en 15 s ; enregistrement de la FC de repos et de la FC max dans le carnet de l'élève.
- Nouvel onglet « 📓 Carnet » dans la barre du haut de l'enseignant, et bouton « 📓 Mon carnet » en haut de la tablette élève.
- Carnet · « 🧭 Qui prépare l'entraînement ? » : une case par partie (échauffement, courses, tests VMA, jeux, bilan). Cochée, la partie est imposée par l'enseignant ; décochée, l'élève la prépare lui-même. Tout coché : carnet entièrement pré-rempli ; rien coché : l'élève prépare tout ; sinon, en partie. Boutons « Tout imposer » et « Tout laisser à l'élève ».
- Ce que l'élève prépare, avec les mêmes informations que l'enseignant :
  - échauffement : exercices de la bibliothèque et durées, ordre, départ possible d'un échauffement proposé, durée totale ;
  - courses : durée fixe ou distance fixe, séries (durée ou distance, % de VMA, récupération, en trottinant), copie de série ; calcul pour sa VMA : vitesse, distance et plots, ou temps et un plot toutes les … s ; après la course, ce qu'il a réalisé et son % de VMA ;
  - test VMA : choix du test, but et déroulement, résultat et VMA calculée (demi-Cooper : distance ÷ 100 ; VAMEVAL et Gacon : vitesse du dernier palier) ;
  - jeu : choix du jeu, objectif, ce qu'il a réussi ;
  - bilan : choix des éléments (analyse, j'ai aimé, ce que j'ai appris) et un bilan libre.
- L'enseignant récupère les entraînements de tous avec 📥 Récupérer les saisies : tableau « 📥 Entraînements préparés par les élèves » dans l'onglet Carnet, mention dans Bilans › Données des élèves. L'aperçu de la tablette montre les parties à préparer.
- ⚙ Réglages : chez l'enseignant, le bouton s'appelle « ⚙ Réglages » et réunit les réglages de l'application et les réglages pédagogiques (tableau des élèves, options du tableau, piste et plots, courses et séries, contrats, échauffements, grilles d'évaluation, carnet). Chez l'élève, ⚙ Réglages ajoute « Ma tablette » (coureurs de la tablette, nom du carnet). Le contraste ◐ et la taille du texte restent où ils sont, y compris en mode Animer.
- Anglais : tous les nouveaux textes des écrans élèves sont traduits.

Version 8.8.5-alpha (11 décembre 2026) : expérimentale · attendus par course, projet lié, piste dans la Séquence, données des élèves
- Classes & élèves : la console de contrôle vient après le choix de la classe.
- Options (console et cockpit) : « Attendus de l'enseignant » n'est plus une option, puisqu'il est obligatoire. La forme du jour rejoint « Projet de l'élève ».
- Tableau des élèves · 🎯 Attendu, course par course de la leçon du jour :
  - en tête de colonne, une case par course (C1, C3…) pré-remplie avec le % des séries ; la changer règle toute la classe pour cette course ;
  - chaque case montre une ligne par course (course active en gras, valeur propre à l'élève en bleu) ;
  - « 🔍 Détailler » ouvre une saisie par course pour chaque élève.
- Projet de l'élève lié : le % de VMA saisi dans le tableau des élèves est le même que dans la Leçon du jour (🔮 Projets des élèves, sous le chrono, avec l'attendu à côté). Le modifier à un endroit le modifie à l'autre. L'estimation annoncée (enseignant ou tablette) s'affiche sous le projet dans le tableau.
- Je prépare : l'onglet « Piste & plots » est retiré ; ses réglages sont dans un long onglet repliable en tête de la Séquence, avec le rappel de la piste. Les anciens liens (« 🏟 Régler » de l'accueil) l'ouvrent.
- Bilans › Toutes les courses : nouveau tableau « 🧒 Données des élèves » du jour : pour chaque course, attendu, projet et % de VMA réalisé ; estimation annoncée ; carnet (balise et FCE réussies, effort ressenti, bilan) ; grilles d'auto-évaluation et d'observation (un degré par pilier). Les colonnes suivent les options du cockpit.

Version 8.8.4-alpha (11 décembre 2026) : expérimentale · cockpit des élèves et du carnet
- Accueil (cockpit) : deux nouveaux onglets à côté de Avant, Pendant, Après.
  - « 👥 Élèves » : les options du tableau des élèves, chacune avec un bouton Activé / Désactivé, le rappel de ses réglages et ses réglages détaillés :
    - 🧑 Informations élèves : filles / garçons, naissance et FC, test de Ruffier-Dickson ;
    - 🤝 Groupes & équipes : colonne Équipe et groupes sous le tableau ;
    - 📝 Auto-évaluation et observation : grille de la classe, moment, lien vers les piliers et les binômes ; désactiver garde le réglage, qui revient à la réactivation ;
    - 🎯 Attendus de l'enseignant : toujours affichés (obligatoires) ; course, attendu de la classe, forme du jour, saisie élève par élève, réglages série par série ;
    - 🗒 Projet de l'élève : contrat choisi ou imposé, estimation et stratégie demandées sur la tablette.
  - Une option activée ajoute sa colonne au tableau, où elle se règle ; désactivée, la colonne disparaît. Les données saisies sont gardées.
  - « 📓 Carnet de l'élève » : carnet proposé ou non, puis chaque partie à activer (leçon du jour, échauffement, fréquence cardiaque, balise, ressentis, analyse, thème aimé, ce que j'ai appris, élève inapte) avec le rappel de ses réglages, le lien vers tous les réglages, et l'aperçu du carnet que l'élève remplit.
- Classes & élèves : console de contrôle en haut de la page (présents, élèves qui courent, course, contrat, et les cinq options avec leur rappel) ; bouton « ⚙ Régler en détail dans le cockpit ». Les cases « Colonnes affichées » sont remplacées par la console.
- Correctif : après une saisie de l'attendu de la classe, d'une course ou d'une grille d'évaluation, l'écran se redessine sans erreur quand le champ perd le focus.

Version 8.8.3-alpha (11 décembre 2026) : expérimentale · tableau des élèves et carnet
- Tableau des élèves :
  - la colonne « Présence » (présent, absent, inapte) passe avant « Court » ; bouton « ✓ Tous présents » en tête de colonne ;
  - 🎯 Attendu pré-renseigné : la tête de colonne affiche le % de VMA des séries de la course (ex. 85) ; le changer règle l'attendu de toute la classe (ex. 85 ou 80-90), le vider revient aux % des séries ;
  - chaque case montre l'attendu qui s'applique à l'élève ; « 🔍 Détailler » (ou un clic sur une case) ouvre la saisie élève par élève, un second clic la referme ;
  - nouvelle colonne 📝 Évaluation : aucune, auto-évaluation, observation ou les deux ; la tête de colonne règle toute la classe, chaque ligne règle un élève (« propre à l'élève »). Le réglage part avec le QR de la séance.
- Mes élèves › Observation : rappel des élèves qui ont une grille propre, bouton pour revenir au réglage de la classe pour tous.
- Tablette élève : la grille d'évaluation suit le réglage de chaque élève (un élève sans grille n'apparaît pas dans la liste).
- Carnet de l'élève :
  - nouvelle partie « 📋 Ma leçon du jour » : programme de la Séquence ; pour chaque course, les séries (durée ou distance, % de VMA, récupération) et l'attendu de l'élève ; pour un test VMA, son but et « Comment se déroule le test ? » ; pour un jeu, son but ;
  - Mes élèves › Carnet de l'élève : nouvelles cases (leçon du jour, détail des courses et des jeux, tests VMA, échauffement) et choix de l'échauffement imposé ou au choix, sans quitter l'écran ;
  - en bas de page, « 👁 Aperçu de la tablette élève » : le carnet tel que l'élève le voit, pour l'élève choisi, sans rien enregistrer.
- Anglais : textes de la leçon du jour, des tests VMA et des jeux ajoutés au dictionnaire des écrans élèves.

Version 8.8.2-alpha (10 décembre 2026) : expérimentale · chasubles et contrats
- Groupes & équipes :
  - nouveau mode par défaut « 🎽 Chasubles selon la VMA », d'après le tableau de l'équipe EPS : 8-8,5 blanc · 9-9,5 rouge · 10-10,5 bleu ciel · 11-11,5 jaune fluo · 12-12,5 vert clair · 13-13,5 bleu · 14-14,5 noir · 15-15,5 vert foncé · 16-16,5 jaune foncé · 17-17,5 orange · 18-18,5 rose · 19-19,5 violet (blanc en dessous de 9, violet au-dessus de 19,5) ;
  - couleur d'une équipe en un clic : toucher sa pastille, puis la couleur voulue ; une équipe au nom de couleur change de nom, une équipe au nom libre garde son nom et prend la couleur ;
  - les couleurs blanc, bleu ciel, jaune fluo, vert clair, vert foncé, jaune foncé sont reconnues partout (tuiles, piste, légendes).
- Tableau des élèves :
  - 🎯 Attendu : sous la case, les % de VMA des courses de la leçon du jour (course active en gras) ;
  - 📝 Projet : converti selon le type de course : nombre de plots (durée fixe), temps attendu (distance fixe), distance attendue à chaque signal, par exemple « ≈ 165 m en 1 min » (passage de balise).
- Chrono (mode normal et mode Animer) : chaque tuile affiche « 🎯 attendu », l'attendu de l'enseignant converti selon le type de course : plots (durée fixe, ex. 11-12), temps (distance fixe, ex. 3:57-4:27), mètres par signal (passage de balise, ex. 180-205 m).

Version 8.8.1-alpha (10 décembre 2026) : expérimentale · réglages simplifiés
- Classes & élèves :
  - le tableau des élèves contient les contrats de la course choisie au-dessus : 🎯 attendu de l'enseignant (% VMA, ex. 85 ou 80-90 ; sinon celui du groupe, de la classe ou de la série, affiché en gris), 📝 projet de l'élève (% VMA pour toute la course, avec l'équivalent en plots ou en temps), 💪 forme du jour ;
  - « ⚙ Individualiser » ouvre l'écran Contrats (série par série, validation, suivi individualisé) ;
  - Groupes & équipes sous le tableau (l'onglet séparé est retiré ; l'ancien lien y mène).
- Contrats › Projet choisi par l'élève : un projet saisi vaut pour toute la course (plots ou temps ⇄ % VMA) ; « ▾ Série par série » ouvre le détail si besoin.
- Tablette élève · J'observe : bouton « 🎯 J'anime » qui ouvre le chrono en grand, plein écran, pour relever les passages du camarade.

Version 8.8.0-alpha (10 décembre 2026) : expérimentale · réglages par classe, passage de balise
- Réglages propres à chaque classe : séquence, courses et séries, piste et plots, barème et pénalités, contrats, échauffements, observation, carnet, affichage des élèves, cartes, boîte à outils. Changer de classe ne modifie plus les réglages de l'autre.
  - Données existantes : chaque classe reçoit une copie des réglages communs d'avant ; rien n'est perdu.
  - Nouvelle classe : reprend les réglages de la classe active, avec une séquence vierge.
  - Classes & élèves : « 📋 Reprendre les réglages d'une autre classe » (après confirmation).
  - Restent communs : code enseignant, réglages de cette tablette, langue de l'enseignant, application.
  - Changer le type d'une course ou la supprimer ne touche plus que la classe active.
  - Tablette élève : les réglages reçus par le QR de séance vont à la classe reçue.
- Passage de balise · signal régulier : une série par signal, enchaînées sans récupération (ex. 6 min avec un signal toutes les 60 s → 6 séries de 1 min) ; recalcul quand on change le signal ou la « Durée de la course » ; retour en durée fixe : séries d'origine restaurées.
- Chrono en passage de balise (Leçon du jour, mode Animer) : chaque tuile montre seulement ⏩ en avance et ⏪ en retard (propres à ce mode) et les pénalités ; ni plots ni tours.
- Pénalités identiques pour durée fixe, distance fixe et passage de balise (marche, arrêt, changement de rythme…), réglées une seule fois dans Barème & pénalités ; la case « Pénalités » propre à chaque course est retirée.

Version 8.7.6-alpha (9 décembre 2026) : expérimentale · anciens iPad
- Photos de QR (« 📷 Photo du QR », « 🖼 Choisir des photos ») : correction d'un défaut qui empêchait de lire toute photo de plus de 1 600 pixels (donc les photos de l'appareil) sur les tablettes sans lecteur de QR intégré, dont les iPad. Chargement de la photo moins gourmand en mémoire ; message plus précis en cas d'échec.
- Fichiers (CSV de classe, sauvegarde, fichier de séance ou de saisies, fichier d'un collègue) :
  - les sélecteurs de fichier ne sont plus masqués par « display:none » et n'imposent plus d'extension, deux points qui peuvent bloquer le choix d'un fichier sur iOS 12 ;
  - lecture compatible iOS 12 (sans File.text(), qui n'existe qu'à partir d'iOS 14) ;
  - CSV enregistré par Excel (Windows-1252) : les accents sont relus correctement.

Version 8.7.5-alpha (9 décembre 2026) : expérimentale · projet en plots ou en % de VMA
- Projet choisi par l'élève : pour chaque série, saisir le nombre de plots (course au temps) ou le temps visé (course sur distance), ou bien le % de VMA ; l'autre valeur est calculée d'après la VMA de l'élève. « auto » signale une valeur proposée automatiquement ; vider une case y revient.
- Suivi individualisé rangé dans la partie « Attendus de l'enseignant » (bouton « 📋 Ouvrir le suivi individualisé »).

Version 8.7.4-alpha (9 décembre 2026) : expérimentale · séquence vierge
- La séquence ne propose plus ni titre ni contenu : chaque séance est vide (date, titre, contenus, piliers et remarques à remplir par l'enseignant). Le champ titre indique seulement « Titre de la séance n ».
- Les anciennes propositions encore intactes (titre, piliers et contenus d'origine, sans date ni remarque) sont retirées à l'ouverture ; une séance modifiée ou datée est conservée telle quelle.
- « ↺ Séquence par défaut » devient « 🗑 Vider la séquence » (avec confirmation).

Version 8.7.3-alpha (9 décembre 2026) : expérimentale · évaluation et bilan réorganisés
- Menus enseignant :
  - 👥 Mes élèves : Classes & élèves · Groupes & équipes · 👀 Observation (déplacée depuis Je prépare) · Carnet de l'élève.
  - 🗓️ Je prépare : Séquence · Courses & séries · Piste & plots · Contrats.
  - 🎓 J'évalue : 🧭 Positionner (positionnement, auto-évaluation et observation, élèves / enseignant, suivi du cycle) · 🧱 Piliers & maîtrise (ancien « Paramétrage du cycle ») · 🏅 Évaluation de fin de cycle · 🃏 Cartes de compétences.
  - 📊 Je fais le bilan (nouveau) : Synthèse de la course · Passages & régularité · Toutes les courses · 🗂 Historique.
  - ⚙️ Paramètres : Signaux sonores · Barème & pénalités · Table % VMA · Affichage élèves · Sécurité · Données · Application (cycle, historique et évaluation de fin de cycle en sont retirés).
  - 📲 Je partage : QR de séance · Récupérer les saisies · Fiches PDF & tableaux.
- Contrats : « Attendus de l'enseignant » et « Projet choisi par l'élève » ; le mot « pilotage » est remplacé par « Suivi individualisé » partout.
- Carnet de l'élève : « Projets de course reçus » (avant la course : estimation, stratégie) et « Carnets de séance reçus aujourd'hui » (pendant et après : balise, FC, ressentis, bilan), avec une explication en tête d'écran.
- Séquence : nombre de séances réglé ici ; séances passées rangées en bas (« 🗂 Séances passées »), la prochaine séance en haut.
- Positionner : piliers de la leçon (par défaut) ou tous les piliers ; leçon globale en fin de séance (par défaut pour un nouveau cycle ou un cycle sans positionnement) ou chaque course.
- Observation : « Auto-évaluation uniquement », « Observation d'un camarade » ou les deux ; le plan « Qui observe qui » n'apparaît que si l'observation est choisie ; le terme « co-observation » est retiré.
- Cartes de compétences : choix des cartes proposées, cartes ajoutées par l'enseignant ; une carte ajoutée est envoyée à l'élève avec la validation (QR) et rejoint sa collection.
- Paramètres › Affichage élèves : outils de la « Boîte à outils » proposés aux élèves (transmis par le QR de séance) ; langue des écrans élèves choisie par l'enseignant : français, anglais ou au choix de l'élève.
- Table % VMA : toujours ouverte.
- Écoute des consignes : lecture en phrases courtes mises en file (fiable sur téléphone), bouton 🔊 affiché par défaut quand l'enseignant le propose, nouvel appui pour arrêter, rappel de couper le mode silencieux.

Version 8.7.2-alpha (9 décembre 2026) : expérimentale · évaluation réglable, contrats simplifiés
- Auto et co-évaluation (Je prépare › Observation & co-observation) : tout se règle.
  - Piliers évalués : ceux de la séance, ou un choix de l'enseignant.
  - Affiché sous chaque pilier : « Ce que j'apprends », critères à observer, descripteurs des degrés (chacun activable).
  - Critères ajoutés par l'enseignant, évalués en 4 degrés, avec descripteurs facultatifs.
  - Remarque écrite de l'élève (auto) ou conseil au camarade (co), transmise avec les saisies.
  - Co-évaluation : camarade au choix de l'élève, ou binôme prévu par le plan de co-observation.
  - Résultats (J'évalue › Piliers › Auto & co-évaluation) : colonnes des critères ajoutés et des remarques ; bouton « ⚙ Régler l'auto et la co-évaluation ».
- Contrats (Je prépare › Contrats) :
  - encadré « Attendu, projet, contrat : qui décide quoi ? » en tête d'écran ;
  - Attendus : « ✓ Valider pour toute la classe » (projet de l'élève, sinon l'attendu) ;
  - « 📝 Projet de course · choisi par l'élève » : projet choisi ou valeur proposée automatiquement, validation élève par élève ou « ✓ Valider pour tous » ; le tableau série par série s'ouvre seulement à la demande (« ▾ Ouvrir le détail ») ;
  - le tableau de pilotage devient le « 📋 Suivi individualisé », replié par défaut (ouvert directement par le bouton « Pilotage » de l'accueil).
- Accueil enseignant : encadré « Conditions d'enseignement » (piste ou couloir, espacement des plots, plots par tour, soucoupes) juste après l'objectif de la leçon, avec le bouton « 🏟 Régler ».

Version 8.7.1-alpha (9 décembre 2026) : expérimentale · séances validées, réussite selon le type de course
- Séquence :
  - « ⚙ Créer ou régler » (dans « ＋ Échauffement », « ＋ Tests VMA », « ＋ Jeux », « ＋ Courses », « ＋ Évaluation ») ouvre l'écran de réglage avec un bandeau « Séance n de la séquence » ; ce que l'enseignant y crée est ajouté aux contenus de la séance au retour.
  - L'échauffement imposé dans J'anime › Échauffement devient aussi celui de la séance partagée.
  - « ✓ Valider la séance » dès qu'elle a au moins un contenu et un pilier ; une séance validée modifiée est à revalider.
  - « ▶ Ouvrir dans la Leçon du jour » : la séance est datée d'aujourd'hui (une autre séance prévue aujourd'hui perd sa date, après confirmation), sa première course devient la course active, la Leçon du jour s'ouvre. « 📲 Partager (QR de séance) » et le bouton « 📲 Partager la séance » de la Leçon du jour ouvrent le QR de séance.
- Réussite d'une série (Barèmes et pénalités) : le réglage suit le type des courses programmées. Courses au temps : écart en plots ou en % de la distance (pas de 0,5 plot si les soucoupes sont activées). Courses sur distance : écart en % du temps visé (les seuils vert et orange sont déplacés ici). Un onglet par type quand les deux existent ; les points du contrat sont rappelés ; le bloc reste visible quand le contrat ne rapporte pas de points.
- Réglages transmis aux élèves vérifiés :
  - correction : dans le QR de séance de la 8.7.0, le réglage de réussite écrasait l'option « soucoupes » (les tablettes élèves la recevaient toujours activée) ; clés séparées ;
  - auto-évaluation et co-évaluation sur la tablette élève : seulement les piliers de la séance partagée ;
  - Paramètres › Affichage élèves : récapitulatif de ce que la tablette élève proposera pour la leçon du jour (séance, grille, moment, piliers).
- Navigation enseignant : le bouton retour mène toujours à l'accueil (⌂ Ma leçon du jour), jamais à une page intermédiaire.
- Crédit « Version d'origine du module Demi-fond : Romain CHAUVIRE » retiré de « À propos », du README et des documents de référence, à la demande des autrices et auteurs.

Version 8.7.0-alpha (9 décembre 2026) : expérimentale · nouvelle architecture enseignant, réglages élèves, anglais
- Mode enseignant réorganisé en cinq univers, sans doublon (chaque écran a une seule place) :
  - 👥 Mes élèves : Classes & élèves · Groupes & équipes (sorti de « Classes & élèves ») · Carnet de l'élève (le projet de course demandé aux élèves est placé avant le carnet).
  - 🗓️ Je prépare : Séquence · Courses & séries · Piste & plots · Contrats · Observation & co-observation (nouvel écran : rôles d'observation, grilles de ressentis, rôle, équipe et groupes suivis des élèves inaptes).
  - 🏃 J'anime : Leçon du jour · Échauffement · Tests VMA · Jeux (les quatre jeux réunis sur une page).
  - 📊 J'évalue : Synthèse de la course · Passages & régularité · Toutes les courses · Piliers & maîtrise.
  - ⚙️ Paramètres : paramétrage du cycle · historique · évaluation de fin de cycle · signaux sonores · barèmes et pénalités · table VMA de référence · affichage et accessibilité des élèves · sécurité · données et sauvegardes · application.
  - Les anciens liens mènent au nouvel emplacement. Aucune fonction retirée.
- Grilles de ressentis modifiables : l'enseignant ajoute une grille, renomme une grille ou un niveau, ajoute ou retire un niveau, revient aux grilles d'origine. Les grilles partent avec le QR de la séance.
- Réussite d'une série réglable (Barèmes et pénalités) : écart au contrat en plots (réglage d'origine : vert à moins d'un quart de plot, orange à 1 plot près) ou écart en % de la distance (vert et orange réglables). Les couleurs, légendes et critères affichés suivent le réglage ; les anciens résultats ne sont pas recalculés.
- Classe de démonstration présente à l'ouverture, supprimable complètement (élèves, courses, historique) depuis Classes & élèves ou Paramètres › Données, et que l'on peut remettre.
- Tablettes élèves : bouton « ⚙ Réglages » (taille du texte, lecture facilitée, contraste, écoute des consignes, langue) ; l'enseignant choisit les réglages proposés. Le mode enseignant s'ouvre depuis ces réglages, avec le code ; le bouton séparé est retiré.
- Écrans élèves en anglais (au choix de l'élève) : textes, boutons, quiz, mini-BD, fenêtres, messages et voix. Les noms des élèves, des classes et des équipes ne sont pas traduits. Le mode enseignant reste en français.

Version 8.6.0-alpha (9 décembre 2026) : expérimentale · nouvel accueil, contrats dans « Je prépare »
- Accueil élève redessiné dans l'esprit d'un menu de jeu vidéo sportif.
  - Bandeau panoramique compact (environ 110 à 170 px de haut au lieu de 270 à 330) avec le seul titre « N'EPS numérique · Demi-fond ».
  - Phrases d'accroche retirées (« À toi de jouer ! », « J'apprends en EPS, je bouge pour la vie. »).
  - Trois tuiles de sélection en grille : « En EPS » en grand, « Mon entraînement », « Ma boîte à outils ». Illustration plein cadre, dégradé sombre sous le texte, liseré et accent de couleur propres à chaque rubrique, coins arrondis.
  - Titres en police condensée du système (Avenir Next Condensed sur iPad), textes dans la police du système ; aucune police téléchargée.
  - Survol et appui légers (200 ms), désactivés si l'appareil demande moins d'animations ; aucune animation permanente.
  - Mêmes intitulés, mêmes liens, mêmes illustrations ; les rubriques apparaissent dès l'ouverture, sans défilement, sur tablette et ordinateur.
  - Le bouton « Aide · installer l'application » ne passe plus sous la version et les auteurs.
- Les contrats sont rangés dans « Je prépare » : onglet « 🎯 Contrats » après « Courses & séries », mis en évidence sous « Leçons ». L'univers séparé « Les contrats » est retiré ; les anciens liens mènent au même écran.
- Auteurs affichés : Emilie BIDAULT et Quentin DELISLE (signature, À propos, fiches PDF, propriétés des PDF, manifeste, README). Le crédit historique « Version d'origine du module Demi-fond : Romain CHAUVIRE » est conservé dans « À propos » et le README.

Version 8.5.3-alpha (9 décembre 2026) : expérimentale · illustrations « jeu vidéo »
- Les 56 illustrations sont maintenant dans le style « jeu vidéo » de l'accueil et des chapitres (38 remplacées).
  - Série du 9 décembre : 8 exercices d'échauffement, 5 footings, 3 récupérations, l'échelle d'effort (5), « Le métronome », « Avant de partir », « Je choisis une séance », et les bandeaux Séquence, Passage de balise, Contrats et carnet de l'inapte.
  - Série « 9 corrections » : Présence, Échauffement, « Entre deux séances », « Courir pour le plaisir », « Mes premiers pas », la boîte à outils, l'espace personnel (parc) et « Je récupère ».
  - Deux dernières images : la piste avec les élèves (parcours « En EPS », élève en fauteuil compris) et « Je cours en famille » (trois générations).
- 30 petits logos de marque effacés sur 12 images (vestes, chaussures, shorts, maillots, dossier de fauteuil).
- Textes de description (lecteurs d'écran) mis à jour pour la boîte à outils, le parc, « Je récupère » et « Je cours en famille ».

Version 8.5.2-alpha (9 décembre 2026) : expérimentale · illustrations v8.5
- 27 illustrations remplacées, dans le style de l'accueil et des chapitres : 8 exercices d'échauffement, 5 footings, 4 récupérations, les 5 images de l'échelle d'effort, 3 séances (sans texte dans l'image), « Avant de partir » et « Je choisis une séance ».
- 6 nouvelles illustrations en bandeau : Échauffement (enseignant et carnet de l'élève), Séquence, Présence du jour, carnet de l'élève inapte, réglages du Passage de balise, Contrats.
- Retouches avant intégration : une silhouette parasite effacée à l'arrière-plan de « Passage de balise » ; de fausses lettres effacées sur le tableau de « Séquence ».
- Formats légers, comme les autres images : JPEG pour les anciens iPad, WebP pour les appareils récents. Dimensions inchangées pour les images remplacées. Les nouvelles images sont en cache pour le hors connexion.
- Textes de description (lecteurs d'écran) mis à jour pour « Avant de partir » et « Je choisis une séance ».

Version 8.5.1-alpha (9 décembre 2026) : expérimentale · VAL-01 validation sur iPad
- Nouvel écran « 🩺 Vérifier cet appareil » : Paramètres › Application (enseignant), ou ⓘ À propos (toutes les tablettes, élève compris).
- Vérifications automatiques, sur des données fictives : système et version d'iOS, installation sur l'écran d'accueil, date de l'appareil, enregistrement, hors connexion, fonctions du navigateur (caméra, son, lecteurs QR). S'y ajoutent la fabrication et la relecture de QR (compressés et « mode photo »), le calcul des jours de la fenêtre de séance (changements d'heure compris), la fabrication d'une fiche PDF, et la durée d'enregistrement et d'affichage des écrans.
- Fiche PDF de test de 2 pages, pour vérifier la visionneuse sur l'iPad. Test du son.
- Grille de 16 contrôles manuels (8 sur la tablette enseignant, 8 sur la tablette élève) : Réussi, Échec ou Non testé, avec une note. Les réponses restent sur la tablette, à part des données de la classe.
- Rapport sans nom d'élève, à copier, partager (mail, message) ou enregistrer en texte.

Version 8.5.0-alpha (9 décembre 2026) : expérimentale · séquence, échauffement, présence
- Séquence : séance ouverte sur les tablettes élèves sur plusieurs jours, avec un réglage par l'enseignant. « Avant » s'ouvre J − n jours (3 par défaut), « Pendant » le jour J et « Après » jusqu'à J + n jours (3 par défaut). Les saisies de l'élève sont rangées sous la date de la leçon. Le QR porte la séance du jour, sinon la prochaine dont l'Avant est ouvert, sinon la dernière dont l'Après est encore ouvert. Les anciens QR gardent le fonctionnement « jour du scan ».
- Séquence : les contenus se choisissent par catégorie (Échauffement, Tests VMA, Jeux, Courses, Évaluation), puis par élément. « ⚙ Régler » ouvre le menu de la catégorie. Chaque contenu se retire avec ✕.
- Séquence : les piliers affichés sont ceux retenus dans Piliers & maîtrise. On peut aussi les afficher tous, ou ouvrir le paramétrage pour en ajouter.
- Séquence : la rangée « Ouvrir » est retirée. La séance du jour propose « ▶ Lancer la leçon du jour ».
- Fiches PDF : elles s'affichent dans l'application, avec « ✕ Fermer » toujours visible (touche Échap sur ordinateur) et un bouton « Enregistrer ».
- Élèves : colonne Présence (Présent, Absent, Inapte), avec le bilan du jour et « Tout le monde présent ». Un élève absent ou inapte ne court pas ; « Tous » ne le fait pas courir. Un inapte peut être responsable d'un ou de plusieurs groupes. La présence est transmise par le QR de séance.
- Carnet de l'élève inapte : il apparaît sur la tablette, avec les cases choisies par l'enseignant dans Carnet & projet de l'élève : rôle tenu, suivi des élèves de ses groupes, observations, conseil donné, ce qu'il a appris, et s'il a aimé la leçon. Il est transmis avec les saisies et lisible par l'enseignant.
- Courses & séries : trois types de course (⏱ Durée fixe, 📏 Distance fixe, 🎯 Passage de balise). Les réglages de balise et les boutons ⏩ ⏪ n'apparaissent que pour le type balise. Une ancienne course avec un signal réglé est reconnue comme course à balise. Passer de la durée fixe à la balise n'efface rien.
- Courses & séries : les exemples de course et les modèles de jeux sont retirés (les jeux s'ajoutent depuis la Séquence). Les modèles de course s'affichent seulement s'il y en a ; sinon, la course du bac est proposée. « Enregistrer comme modèle » est conservé.
- Nouveau menu Je prépare › 🔥 Échauffement. Il propose six suggestions, les échauffements de l'enseignant (exercices de la bibliothèque et exercices personnels, durées et ordre réglables) et deux modes : imposé à tous, ou au choix de l'élève parmi une présélection. L'échauffement apparaît dans le carnet de l'élève ; son choix est transmis à l'enseignant. Il est aussi une catégorie de la Séquence.
- Les contrats : « Pilotage & attendus » et « Contrats des élèves » réunis dans un seul écran Contrats (attendus → pilotage des projets → objectifs par série et forme du jour), avec des raccourcis en haut. Aucune fonction retirée ; les anciennes adresses mènent à cet écran.

Version 8.4.2-alpha (9 décembre 2026) : expérimentale · réglages déplacés
- Table % VMA selon la durée : de nouveau réglable, en réglage avancé repliable dans Je prépare › Courses & séries. Elle propose le % de VMA par défaut des séries.
- Projet de l'élève : il se règle désormais dans Mes élèves › 📓 Carnet & projet de l'élève, avec les autres éléments demandés aux élèves (projets reçus compris). L'onglet est retiré de Les contrats ; l'ancienne adresse y mène.

Version 8.4.1-alpha (9 décembre 2026) : expérimentale · retrait de doublons
- Retirés à la demande de l'enseignante : le « Calculateur de la classe » et la « Table % VMA », qui faisaient la même chose que les calculateurs de la boîte à outils.
  - Côté élève : ils disparaissent de Ma boîte à outils ; dans « Avant », le bouton « Calculateur d'allure » ouvre le calculateur commun (% VMA et vitesse cible).
  - Côté enseignant : ils disparaissent des onglets et de l'ancien menu ; l'univers Ressources propose les quatre calculateurs de la boîte à outils et la boîte à outils complète.
  - Les anciennes adresses (outils de la classe, projet/calcul, projet/table) ouvrent les calculateurs communs.
- Les valeurs de la table % VMA sont conservées : elles servent toujours à proposer le % de VMA par défaut à la création des séries. Elles ne sont plus modifiables à l'écran.

Version 8.4.0-alpha (9 décembre 2026) : expérimentale · PED-03 régularité et stratégies
- J'évalue › ⏱ Passages & régularité : tableau de la classe (segments, vitesse moyenne, coefficient de variation, amplitude, évolution début → fin, part des segments dans l'attendu, stratégie observée, mini-courbe).
- Fiche de l'élève : graphique d'allure (attendu en bande ou en droite qui suit la stratégie attendue, projet en tirets, réalisé par segment), indicateurs détaillés (temps moyen, mini et maxi, amplitude, écart-type, CV, vitesse mini et maxi, écarts moyens au projet et à l'attendu, temps estimé dans l'attendu), comparaison de toutes les courses de la séance.
- Distances inégales entre passages : allures normalisées (s / 100 m) et vitesses, jamais de comparaison de temps bruts.
- Stratégies reconnues : allure régulière, accélération progressive, ralentissement progressif, départ rapide puis ralentissement, variations importantes. Seuils réglables par l'enseignant (stabilité 5 %, CV 6 % par défaut).
- Attendus : stratégie attendue facultative (régulière, accélération progressive, départ rapide) par classe, groupe ou élève ; conformité indiquée ; affichée sur la tablette de l'élève.
- Pilotage des contrats : colonne Régularité (CV et stratégie). Historique : stratégie et CV archivés avec chaque résultat.

Version 8.3.0-alpha (9 décembre 2026) : expérimentale · PED-02 chronométrage des passages
- Courses en temps : chaque appui Plot, Soucoupe ou Tour enregistre automatiquement un passage horodaté (temps depuis le départ de la série, distance, chrono général, heure). Aucune manipulation supplémentaire ; un appui prend environ 1 à 2 ms.
- Courses à distance : les tours déjà horodatés (temps depuis le départ individuel, départs différés, vagues et All finishers compris) sont exploités de la même façon.
- Leçon du jour : affichage des temps Essentiel / Intermédiaire / Expert, sans interrompre le chrono. Intermédiaire : dernier temps de passage, temps cible du projet et de l'attendu, écart. Expert : trois derniers passages, vitesse, % VMA, écarts, évolution de l'allure.
- J'évalue › ⏱ Temps de passage : pour chaque élève et chaque série, passage, distance, temps cumulé, temps intermédiaire, vitesse, % VMA, écart au projet, écart à l'attendu.
- Erreurs de saisie : « Annuler » et « −1 correction » annulent le passage correspondant en le gardant dans le journal ; deux appuis trop rapprochés (vitesse impossible) sont fusionnés avec le segment suivant ; un passage oublié peut être ajouté (sans temps) ; un passage saisi chrono arrêté, en pause, hors de la série ou lors d'un départ précédent reste sans temps. Aucun temps n'est reconstitué.
- Pilotage des contrats : colonne Régularité = nombre de segments chronométrés, lien vers le détail.
- Historique : passages archivés avec chaque résultat ; colonne « Passages chronométrés » (« non mesurable » pour les anciennes courses).
- Correctif 8.2 : « Effacer cette course » et « Nouvelle séance » gardent désormais les attendus, validations et projets initiaux, comme les contrats.

Version 8.2.0-alpha (9 décembre 2026) : expérimentale · PED-01 contrats pédagogiques
- Les contrats › 📋 Pilotage & attendus : l'enseignant définit ses attendus en % de VMA (valeur ou fourchette, objectif ou consigne) pour toute la classe, un groupe ou un élève, course par course. Priorité : élève › groupe › classe › % de la série ; rien n'est écrasé. Copie possible vers les autres courses.
- Tableau de pilotage : Élève · VMA · Attendu · Projet élève · Contrat validé · Réalisé · Régularité · Analyse. Le projet est le contrat saisi (%, plots ou temps) ou la stratégie de la tablette élève, avec sa source.
- Trois écarts distincts (projet/attendu, réalisé/projet ou validé, réalisé/attendu), en points de % de VMA, avec tolérance réglable (2,5 par défaut). Analyse descriptive, sans note ni niveau automatique. Détail série par série.
- Filtres : manquants, dans la cible, inférieurs, supérieurs, à ajuster, validés, résultats disponibles ou manquants, accompagnement.
- Valider un projet ; proposer un ajustement (le projet n'est pas modifié) ; l'appliquer après confirmation. Le projet initial est conservé dès qu'un contrat existant est modifié.
- Tablette élève (Mon projet de course) : « Ce que ton enseignant attend », avec vitesse et temps par plot, et la proposition d'ajustement éventuelle. Transmis par le QR de séance (champ facultatif, ignoré par les anciennes versions).
- Historique : chaque résultat archivé garde un instantané attendu / projet / validé / réalisé, indépendant des modifications ultérieures.
- Ma leçon du jour : attendus définis, projets renseignés, manquants, à ajuster, validés, projets maîtrisés.
- Régularité : « non mesurable » tant que les temps de passage ne sont pas enregistrés (chantier PED-02).

Version 8.1.0-alpha (9 décembre 2026) : expérimentale · incrément A de la refonte de l'espace enseignant (UX-02, UX-03, PED-04 en lecture seule)
- Navigation permanente enseignant en 5 accès : Accueil, Élèves, Leçons, Chrono (mis en avant, point vert quand une course tourne), Bilans. Changer d'écran n'arrête jamais le chrono (testé).
- Nouvel accueil enseignant « Ma leçon du jour » : classe, séquence, leçon, course active, effectif, présents, partants, objectif ; onglets Avant, Pendant, Après ; liste de préparation avec accès direct aux écrans à compléter. Indicateurs calculés uniquement à partir des données réelles.
- Six univers pédagogiques (Mes élèves, Je prépare, Les contrats, J'anime, J'évalue, Je partage) et Ressources ; les onglets des écrans suivent désormais ces univers. Chaque fonction garde son écran unique.
- Menu ⚙ Paramètres : affichage, code et verrouillage, sauvegarde et restauration, partage avec un collègue, mise à jour, installation, aide et crédits. Ces fonctions quittent l'écran « Fiches PDF », qui ne garde que les exports pédagogiques.
- Après déverrouillage, l'application ouvre « Ma leçon du jour ». L'ancien menu reste accessible : ⚙ Paramètres › Plan complet.
- Comparaison des versions : une version « -alpha » est antérieure à la version finale du même numéro.
- Aucune donnée modifiée, aucune fonction supprimée (491 actions d'origine toujours présentes).

Version 8.0.2 (8 décembre 2026) : illustrations Gaming Performance
- 19 illustrations remplacées (38 fichiers WebP et JPEG, mêmes noms et dimensions) : accueil, piste, chapitres Avant / Pendant / Après / Mon parcours, rubriques de Mon entraînement (préparer, s'échauffer, courir, carnet), récupération (hydratation, repos), mode famille (conversation, relais), séances (allures, coach, conversation, ensemble, pause).
- Série v2 (cadrages refaits, élève en fauteuil sur Mon parcours). Petits logos évoquant une marque de sport effacés par retouche locale sur 11 images (maillots et débardeurs), conformément à la charte : aucune marque identifiable.
- Images recompressées : 1,5 Mo au lieu de 2,0 Mo pour ces fichiers. Logo inchangé. Les 31 autres illustrations sont conservées.
- Nouveau nom de cache : les tablettes récupèrent les nouvelles images à la mise à jour.
- Service worker : à la mise à jour, les fichiers sont redemandés au serveur sans passer par le cache du navigateur. Sans cela, une image remplacée pouvait rester l'ancienne pendant une dizaine de minutes après la mise à jour.

Version 8.0.1 (8 décembre 2026) : correctif R01 (fonction withCourse en double)
- Correction d'un défaut introduit en 7.2 : deux fonctions portaient le même nom (withCourse). La seconde remplaçait la première ; les appels qui passaient l'identifiant d'une course revenaient silencieusement à la course 1.
- Conséquences corrigées, quand une leçon comporte plusieurs courses : archivage dans l'historique (la 2e course et les suivantes recevaient les plots de la course 1), bilan multi-courses et export de synthèse, statistiques de cycle, calcul des décalages des départs différés et All finishers.
- Les historiques déjà enregistrés ne sont pas recalculés automatiquement. Les données brutes des courses en cours restent intactes ; une leçon à plusieurs courses archivée avec la 8.0.0 peut être archivée de nouveau.
- Aucune autre modification.

Version 8.0.0 (5 décembre 2026) : version finale « J'apprends en EPS, je m'entraîne pour moi, je bouge pour la vie »
- Passerelles EPS → pratique personnelle : 8 liens (contrat → préparer ma sortie, allure → Le métronome, intensité → défi conversation, observer → courir avec un proche, analyser → carnet de bord, échauffement → préparer seul mon échauffement, réguler → adapter à mes sensations, autonomie → construire une séance), chacun avec une mini-BD liée. Page « Mes passerelles », rappels dans En EPS, le chapitre Après et Mon entraînement.
- L'enseignant peut joindre au QR de séance des suggestions facultatives (passerelles et mini-BD), dans Tablettes élèves → QR de la séance. Rien ne revient vers l'enseignant : la pratique personnelle n'est ni obligatoire, ni suivie, ni notée ; le carnet personnel n'est jamais transmis.
- Harmonisation : code et styles des anciens écrans supprimés (3 fonctions, 48 sélecteurs CSS), nom accessible ajouté automatiquement aux champs des tableaux de saisie.
- Allègement : illustrations des chapitres et des bandeaux réduites à leur taille d'affichage ; seules les images WebP sont préchargées pour le hors-connexion, les JPEG de secours des anciens iPad sont mis en cache au premier affichage (téléchargement à l'installation : environ 5,8 Mo au lieu de 7,6 Mo).
- Campagne de tests complète : voir docs/RAPPORT-TESTS.md.

Version 7.8.0 (5 décembre 2026) : ressources pédagogiques et gamification raisonnée
- 11 mini-BD (cœur, essoufflement, départ trop rapide, courir plus longtemps, VMA, choix de l'allure, échauffement, récupération, effort trop important, sortie en sécurité, construire sa séance) : situation concrète, personnages récurrents (Léo, Inès, Maya, Sam, Mme Diallo), 4 cases, dialogues courts, explication, « À retenir », lecture audio. Textes en HTML, indépendants des images.
- Quiz : 3 situations par thème (33 questions), réponses mélangées, explication pour chaque réponse choisie et rappel de la bonne réponse, réessai illimité ; connaissance vérifiée quand les 3 réponses sont justes.
- Mes connaissances : mini-BD lues, connaissances vérifiées avec leur « À retenir ».
- 10 cartes de compétences à collectionner, chacune liée à un apprentissage. Trois preuves distinctes : déclarée par l'élève, connaissance vérifiée par quiz, validée par l'enseignant (QR affiché dans Outils pour les élèves → Cartes de compétences, scanné par l'élève). Les traces du carnet sont de simples indices : aucune carte n'est attribuée automatiquement, ni selon les kilomètres ni selon la vitesse. Pas de classement, pas de série quotidienne.
- Tout est enregistré dans les données personnelles (export, import et effacement compris).

Version 7.7.1 (5 décembre 2026) : illustrations définitives de l'échelle de ressenti (même personnage, cinq niveaux d'effort).

Version 7.7.0 (5 décembre 2026) : boîte à outils commune
- Accessible depuis l'accueil élève, le parcours En EPS (accueil et chapitre Avant) et Mon entraînement ; retour vers l'espace d'origine. Navigation en quatre catégories.
- Calculateurs : vitesse, allure, distance, durée (deux valeurs connues → les autres) ; % VMA et vitesse cible ; temps de passage aux 50, 100, 200, 400 m et au km ; repères selon la piste (plots, tours, distance), valeurs de la classe proposées. Saisie vérifiée : nombres, virgule, format min:s, zéro, négatif, valeurs incohérentes, valeurs improbables.
- Transferts uniquement sur action de l'élève : ajout d'un bloc dans une séance personnelle ; estimation du projet de course EPS (avec confirmation, séance du jour, estimation demandée, course non commencée).
- Outils de temps lancés dans le chronomètre personnel existant (pas de nouveau moteur) : minuteur, compte à rebours, programmateur d'intervalles (ouvrable dans le constructeur), générateur de signaux ; chronomètre simple avec temps intermédiaires sur la même base de temps.
- Échelle de ressenti en 5 niveaux (respiration, parole, effort, usage), niveaux 1 à 3 conseillés en autonomie, lecture audio.
- Ressources : échauffements, récupération, sécurité, lexique du coureur (20 mots, recherche), mini-BD et quiz annoncés « Bientôt ».
- Calculateur et table % VMA de la classe inchangés, côté élève comme côté enseignant.
- Illustrations provisoires de l'échelle : img/rpe-1 à rpe-5.

Version 7.6.0 (5 décembre 2026) : carnet de bord personnel
- Noter une sortie : date, type de séance, durée prévue et réalisée, distance si connue, contexte (seul, famille, amis), objectif, effort, plaisir, sensations, commentaire, intention pour la prochaine sortie. Récupération automatique des données du chronomètre personnel ; saisie manuelle d'une activité faite sans téléphone.
- Historique chronologique : consulter, modifier, supprimer ; filtres par période, type de séance et contexte.
- Tableau de bord (selon les filtres) : nombre de sorties, temps total, sorties partagées, sorties faites comme prévu, plaisir au fil des sorties, types de séances, temps par semaine, sensations au fil des sorties. Chaque graphique n'apparaît que si les données nécessaires existent ; message qui ne valorise pas le volume ni l'intensité.
- Bilan personnel : ce que j'ai apprécié, appris, trouvé difficile, ce que je veux modifier, mon prochain objectif ; aides tirées du carnet ; bilans précédents conservés.
- Mes données : stockage local séparé (clé demifond-eps-perso), export, import qui fusionne sans doublon, suppression d'une sortie ou d'un bilan, effacement complet en deux confirmations. Rien n'est transmis, pas de compte ni de géolocalisation.
- Migration non destructive des sorties notées avec les versions 7.3 à 7.5.

Version 7.5.1 (5 décembre 2026) : illustrations définitives des exercices d'échauffement, des fiches de récupération, de l'espace famille et de la check-list de sécurité.

Version 7.5.0 (5 décembre 2026) : échauffement, récupération, mode famille, sécurité
- Je m'échauffe : 8 exercices (marche active, mise en mouvement progressive, course lente, mobilité des chevilles, mobilité articulaire, éducatifs, coordination, augmentation progressive de l'allure) avec illustration, consigne, durée indicative, vigilance, intérêt pédagogique et lecture audio.
- 4 échauffements guidés (express, complet, en famille, avant une séance variée) lancés dans le chrono ou insérés dans le constructeur ; chaque exercice peut aussi être ajouté à une séance.
- Je récupère : 6 fiches (retour au calme, hydratation, écoute des sensations, repos, sommeil, entre deux séances), retour au calme guidé, encadré « Quand faut-il s'arrêter ? » (prévenir un adulte, 15 ou 112) présenté comme repères et non comme diagnostic.
- Je cours en famille (7e rubrique) : 7 activités coopératives sans classement (tous au même rythme, meneur tournant, balade active, défi conversation, relais familial en lieu sécurisé, objectif commun, à la découverte) avec règle, durée réglable, organisation, sécurité, adaptations ; lancement au chrono ; carnet prérempli « en famille ».
- Sécurité : check-list « Avant de partir » en 7 points, remise à zéro chaque jour, rappelée dans la préparation et avant de lancer le chrono.
- Illustrations provisoires (recadrages) : img/ex-*, rc-*, fa-*, r-famille, secu.

Version 7.4.0 (5 décembre 2026) : constructeur de séances et chronomètre personnel
- Constructeur : blocs Marche, Marche active, Course tranquille, Course confortable, Variation d'allure maîtrisée, Récupération, Retour au calme, Bloc personnalisé. Chaque bloc : nom, durée ou distance (facultative ; distance seule = fin validée à la main), intensité ressentie, consigne, répétitions avec récupération, signal sonore.
- Ajouter, modifier, monter/descendre, dupliquer, supprimer ; frise colorée et durée totale calculées en direct ; conseils pédagogiques (commencer et finir facile, peu de variations en autonomie).
- Séances enregistrées, renommées, copiées, rouvertes ; toute séance de la bibliothèque peut être ouverte dans le constructeur.
- Chronomètre personnel : écoulé, restant, phase actuelle et suivante, frise de progression, consigne d'intensité, démarrer, pause, reprise, phase suivante, arrêt anticipé. Signaux (bip, double, long), décompte 3-2-1, annonces vocales et vibrations réglables. Plein écran (avec repli sur iPhone) et contraste renforcé.
- Temps calculé à partir d'horodatages (pas de dérive) ; état enregistré à la mise en arrière-plan et à la fermeture ; recalage au retour ; reprise possible après redémarrage de l'application. Aucune géolocalisation.
- Fin de séance : résumé (durée réelle, phases faites, phases raccourcies) prêt pour le carnet de bord.
- Chronomètre personnel totalement séparé des chronomètres scolaires (état et données distincts).

Version 7.3.2 (5 décembre 2026) : illustrations définitives de Mon entraînement (6 rubriques, 8 séances), compressées pour le hors-connexion.

Version 7.3.1 (5 décembre 2026) : illustrations définitives des chapitres En EPS (Avant, Pendant, Après, Mon parcours EPS), compressées pour le hors-connexion.

Version 7.3.0 (5 décembre 2026) : espace Mon entraînement
- Accueil illustré en six rubriques : Je prépare ma sortie, Je choisis une séance, Je m'échauffe, Je pars courir, Je récupère, Mon carnet de bord.
- Assistant de préparation : avec qui, objectif, temps disponible, expérience, forme du jour, lieu, type de séance, repères d'intensité (sensations, ou VMA facultative). Proposition calculée par des règles explicites affichées (« Pourquoi cette séance ? »), sans service extérieur.
- Sécurité : douleur ou malaise → pas de séance, conseil de prévenir un adulte ; très fatigué → pause active très douce ou report ; un peu fatigué → intensité très facile et durée réduite.
- Bibliothèque de 8 séances (Courir pour le plaisir, Mes premiers pas, Le métronome, Je joue avec mes allures, Tous ensemble, Le défi conversation, Ma pause active, Je deviens mon propre coach) : intention, description, durée et niveau modulables, version très facile, phases, repères d'intensité, conseils, enregistrement.
- Intensités faciles par défaut (marche, très facile, facile ; « modéré » seulement en séance variée, jamais pour un débutant ou en version facile).
- Structure de séance réutilisable (phases → étapes minutées) lancée dans un lecteur de séance : grand minuteur, bips et vibration, annonce vocale facultative ; prête pour le futur chronomètre programmable.
- Carnet de bord personnel (sans série ni classement). Tout reste dans les données personnelles du téléphone.
- Vignettes provisoires recadrées dans les illustrations existantes (img/s-*.webp, img/r-*.webp + .jpg).

Version 7.2.0 (5 décembre 2026) : refonte du parcours En EPS
- Leçon du jour : programme, piliers travaillés, objectifs (descripteur visé de chaque pilier), contenus d'enseignement, consignes des courses, lecture à voix haute.
- Trois chapitres illustrés. Avant · Je me prépare : objectifs, contenus, VMA et repères calculés par série (plots ou temps visés, vitesse, temps au plot et au tour), projet de course et contrat, stratégie, intention personnelle, échauffement, rôles.
- Pendant · Je cours et j'observe : écran coureur (contrat, repères, critères de réussite) et écran observateur (partenaire, chrono et saisie existants, objectif / réalisé par série, distance, conseils tirés des relevés, critères des piliers et de la grille). Écrans sobres, contrastés, grandes commandes.
- Après · Je fais mon bilan : résultat, contrat série par série, graphique prévu / stratégie / réalisé en % VMA, questionnaire (effort, plaisir, régularité, sensations), analyse calculée uniquement sur les données relevées, auto et co-évaluation, apprentissages, prochain objectif, envoi.
- Le questionnaire et l'intention sont enregistrés dans le carnet de l'élève : ils partent avec les saisies (QR inchangé) et l'enseignant les voit dans le carnet reçu.
- Mon parcours EPS : séances précédentes enregistrées sur la tablette (résultats archivés au scan d'une nouvelle séance, projets, carnets, auto-évaluations). Aucun historique inventé.
- Images de chapitre provisoires recadrées dans les illustrations existantes (img/chap-*.webp et .jpg).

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
