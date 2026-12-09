# Journal de développement · RunNEPS Essentiel / Demi-fond CA1

Ce journal permet de reprendre le travail dans une nouvelle conversation.

## État au 9 décembre 2026

- **Publié** sur playsireps/Demi-fond :
  - 8.0.1 : correctif R01 ;
  - 8.0.2 : illustrations Gaming Performance v2, logos retouchés, service worker en `cache: "reload"`.
- **Publié** le 9 décembre : 8.1.0-alpha, incrément A de la refonte enseignant (commit d68942f).
- **Publié** le 9 décembre : 8.3.0-alpha (PED-01 + PED-02), commit ee8f375.
- **Livré, non publié** : 8.4.2-alpha (8.4.1 + table % VMA réglable + projet de l'élève dans le carnet). Avant : 8.4.1-alpha. Elle contient PED-03 (autorisé le 9 décembre) et le retrait des doublons « Calculateur de la classe » et « Table % VMA », demandé par l'utilisatrice.

- **Livré, non publié** : 8.7.1-alpha (`lot112` sur la 8.7.0 : séances validées et ouvertes dans la Leçon du jour, réussite selon le type de course, clé `su` du QR, retour à l'accueil, crédit Romain CHAUVIRE retiré à la demande de l'utilisatrice).
- 8.7.0-alpha (nouvelle architecture enseignant, grilles de ressentis modifiables, réussite d'une série réglable, classe démo supprimable, réglages élèves, écrans élèves en anglais). Patchs `lot104` à `lot111` sur la 8.6.0 publiée.
- Anglais : sources de traduction dans `tests/i18n/` (`en_*.txt` et `ex_*.txt` alignés ligne à ligne sur les modèles, `check.py` puis `merge.py` produisent `en.json`, embarqué par `lot110.py`). Pour ajouter un texte élève : ajouter la phrase française et sa traduction dans `extra.json`.

## Décisions prises

1. **Base de travail.** Demi-fond 8.x : les archives RunNEPS, la feuille de route R01–R33 et les protocoles WC-01, WC-02 et MOT-13 n'ont jamais été fournis.
2. **R01.** Une seule fonction `withCourse(cid|course, fn)`. Le correctif RunNEPS de l'utilisatrice utilise `withCourse` + `withCourseObject` : **à aligner** à réception des archives.
3. **Historiques.** Jamais recalculés automatiquement ; une leçon archivée avec la 8.0.0 se réarchive à la main.
4. **Architecture validée par l'utilisatrice** (9 décembre) :
   - cockpit « Ma leçon du jour » ;
   - 6 univers + Ressources ;
   - Paramètres ;
   - navigation à 5 accès.
5. **Principe.** Les univers sont des portes d'accès ; chaque fonction garde **un seul écran de référence**.
6. **Ancien menu conservé**, accessible par ⚙ Paramètres › Plan complet, par sécurité pendant la phase alpha.
7. **Aucune donnée modifiée en incrément A.** Les chantiers PED-01, PED-02, PED-03 et PED-06 modifient le modèle et **attendent l'accord explicite** de l'utilisatrice et leur rattachement aux micro-phases R.
8. **Numéro de version.** « X.Y.Z-alpha » ; `verNum` retire 0,5 pour un suffixe.

## Repères techniques (8.1.0-alpha)

- **Fichier unique** : `index.html`.
- **Code ajouté** :
  - `SECT.u1`, `u2`, `u3`, `u5r`, `u5c`, `u6`, `ur` : groupes d'onglets par univers, marqués `grp: true` ;
  - `uniOf(view, sub)` et `sectOf` (branche enseignant) ;
  - `UNI`, `UNI_REF` (écrans de référence par univers), `renderUni`, `renderParams`, `renderCockpit`, `ckData`, `ckRow`, `renderProfNav`, `navKey`, `profBackBtn` ;
  - action `ckTab`, avec `ui.ckTab`.
- **Navigation** : `#profNav`, placé dans `#topbar` ; la barre passe en `flex-wrap`, et `--hh` suit sa hauteur.
- **Dock** masqué sur `home`, `uni` et `params`.
- **Après déverrouillage** : `go("home")`, soit le cockpit. L'ancien `renderHome` enseignant reste dans le code, sans être appelé : `return renderCockpit()` est placé avant.
- **Textes du cockpit** : classe `ck-sub`, et non `hint`, sinon `foldHints()` les replie derrière « ⓘ Aide » au-delà de 110 caractères.
- **Indicateurs non affichés, faute de donnée réelle** : la réception des QR élèves n'est pas tracée.
- **Compatibilité iOS 12** : aucun `?.`, `??` ni spread d'objet.

## PED-01 (8.2.0-alpha) : repères techniques

- **Données ajoutées**, sans réécrire `targets`, `plotTargets` ni `timeTargets` :
  - `race().att = { c:{min,max,note}, g:{teamKey:{…}}, s:{sid:{…}} }` ;
  - `race().cv = { sid:{ st:"valide"|"ajuster", v:[%], adj, at, from } }` ;
  - `race().pinit = { sid:{ v:[%], at } }` ;
  - `S.settings.scoring.ctTol` (2,5 par défaut).
- **Fonctions** :
  - `ctAtt(s,p)` : priorité élève › groupe › classe › série ;
  - `ctProj(s,p)` : contrat %, plots ou temps, sinon `pj.st2`/`st` du jour ;
  - `ctRow(s)` : 3 écarts et analyse ;
  - `ctStats`, `ctSnap` (archive), `renderPilotage`, `ctEleveHtml` (tablette élève) ;
  - `ctTrace(sid)` : appelée avant toute modification de contrat (`tgt`, `tref`, `tpl`, `ttg`, `tgSame`, `clearTargets`, `bulkPl`, `bulkPct`, `ctApply`).
- **Actions** : `ctF`, `ctDet`, `ctVal`, `ctAdj`, `ctApply`, `ctClr`, `attClr`, `attCopy`.
- **Champs** : `data-att`/`data-key`/`data-k` et `data-cttol`, dans le gestionnaire `change`.
- **QR de séance** : champ facultatif `ct:{cid:{a,v}}`. `applySeance` fixe `r.att` et `r.cv` (vides si absents).
- **Historique** : `results[].ct`.
- **Dock** masqué sur `projet/pilotage`.

## PED-02 (8.3.0-alpha) : repères techniques

### Journal des passages (courses en temps)

`race().ev[sid]` contient une entrée `[p, t, d, k, x, E, w, rid, fl, tAnnul]` par appui :

| Champ | Contenu |
|---|---|
| `p` | série |
| `t` | temps individuel en s, depuis le début de la série (`perStart`) |
| `d` | distance en m |
| `k` | type : `p` plot, `h` soucoupe, `l` tour, `m` oublié ajouté |
| `x` | état : 0 actif, 1 annulé (correction ou ✕), 2 annulé par « Annuler » |
| `E` | chrono général |
| `w` | horodatage (epoch ms) |
| `rid` | `race().evRun`, fixé dans `launch` |
| `fl` | drapeau : `idle`, `fin`, `pause` ou `hors` |
| `tAnnul` | heure d'annulation |

- `counts` reste la **référence du comptage**.
- `evRecord(sid, p, eff)` est appelé par `addPlot` avec l'écart effectif ; le résultat est mis dans `ui.undo`.
- Courses à distance : `psgRows` lit `times[sid][k].laps` (cumulés depuis le départ individuel) ou `lapMarks` (course en cours, `distState`).

### Calcul des segments

`psgRows(s, p)` renvoie les segments entre passages chronométrés.

- **Vitesse plausible** : au plus `psgVmax` (1,6 × VMA, ou 30 km/h sans VMA).
- **Appui trop rapproché** :
  - rattrapage si l'allure combinée avec le segment précédent ≤ 1,35 × l'allure moyenne déjà mesurée (ou l'allure du projet ou de l'attendu) ;
  - sinon double appui, dont la distance est exclue.
- **Écarts** : `gPj` / `gAt` sont des écarts cumulés, `sPj` / `sAt` des écarts par segment, en secondes, positifs = plus lent.

### Affichage, archive et actions

- **Affichage** : `S.settings.cmode` (`ess`, `int` ou `exp`) ; `psgTile` dans `tileHtml` et `tileDist`. `fitTiles` réserve une hauteur minimale de 112 px (Intermédiaire) ou 150 px (Expert).
- **Écran** : `bilans/passages`, rendu par `renderPassages` ; actions `psgSel`, `psgMiss`, `psgDel`, `cmode`. `go` accepte `data-psg`.
- **Archive** : `results[].psg` = une chaîne par série, par exemple « 350p 700p ».
  - Jetons : temps en dixièmes de seconde (« - » sans temps), puis le type, puis éventuellement `!` et un code (`PSG_FL`).
  - `psgArchCount` compte les passages chronométrés.
- **Correctif PED-01** : `newRace` et `newSession` recopient `att`, `cv` et `pinit`.

## PED-03 (8.4.0-alpha) : repères techniques

### Calculs

- **`regSegs(s)`** : segments mesurés de la course active, toutes séries. Chaque segment porte :
  - les positions (d0, d1, t0, t1), la vitesse, le % de VMA et l'allure en s / 100 m ;
  - x, position relative dans la série ;
  - le projet `pj` et la référence attendue `A`, donnée par `attRef`.
- **`regStats(s)`**, à partir de 2 segments :
  - indicateurs : vitesse moyenne, `eq` (distances égales), temps moyen, mini et maxi, allure moyenne, amplitude, écart-type et CV (sur les allures) ;
  - tendance : `chg`, pente de la droite d'ajustement vitesse ~ rang, en % de la vitesse moyenne ; `evo`, dernier tiers par rapport au premier ;
  - stratégie : `lab` (reg, prog, deg, degR, var), `exp` (stratégie attendue), `conf` ;
  - cible : part et temps dans l'attendu (`zP`, `zT`), part à l'allure du projet (`pP`), écarts moyens (`eAm`, `ePm`).
- **Règle de classement** :

| Condition | Stratégie |
|---|---|
| \|chg\| ≤ stab **et** CV ≤ cv | reg (régulière) |
| chg ≥ stab | prog (accélération progressive) |
| chg ≤ −stab | deg (ralentissement) ; degR si le 1er segment dépasse la vitesse moyenne de plus de 8 % |
| sinon | var (variations importantes) |

### Réglages et stratégie attendue

- **`REG()`** : `S.settings.scoring.reg = { stab: 5, cv: 6 }`, réglable via `data-regk` (plafond 50).
- **Stratégie attendue** : `att.{c|g|s}.str` (`reg`, `prog` ou `deg`), saisie par `select[data-k=str]`. `attStr(s)` la résout selon la priorité élève › groupe › classe.
- **Référence évolutive** : `attRef` trace une droite de min à max (ou de valeur − 5 à valeur + 5 si l'attendu est une valeur unique).

### Affichage et archive

- **Affichage** : `regChart` (SVG), `regSpark`, `regIndHtml`. `renderPassages` affiche le tableau de la classe, la fiche de l'élève et la comparaison multi-courses (`withCourse`).
- **Archive** : `results[].rg` est produit par `regSnap`. L'historique affiche la stratégie et le CV.

## 8.4.1-alpha : retrait des doublons (demande de l'utilisatrice)

- **Retirés** : `renderOutilsEl` (vue `outilsEl`), les blocs `calcul` et `table` de `renderVma`, les entrées correspondantes de la boîte à outils (`renderBoiteHub`) et les boutons de « Avant ».
  - `go()` redirige `outilsEl`, `projet/calcul` et `projet/table` vers `tCalc` (onglet `base`, ou `vma` pour l'ancienne table).
- **Ressources** (`UNI_REF.ressources`) : 4 entrées `tCalc` (`base`, `vma`, `pass`, `piste`) et `boite`.
  - `tcBack()` gère le retour : vers Avant (`ui.tcFrom`), vers Ressources (enseignant), sinon vers la boîte à outils.
- **Conservé** : `S.settings.pctTable` et `pctFor`, qui servent au % de VMA par défaut des séries (`setPeriods`, `pctForDist`), ainsi que le champ `pt` du QR de séance. La table n'est plus modifiable à l'écran.
- **Actions disparues** (prévu) : `addPt`, `delPt`, `resetPt`, `calcAuto`, `outOpen`.

## 8.4.2-alpha (demandes de l'utilisatrice)

- **Table % VMA** : `pctTableHtml()`, un `<details>` repliable ajouté sous Je prépare › Courses & séries (`renderSeance`, sous-onglet `courses`).
  - `addPt`, `delPt`, `resetPt` et le champ `data-pt` font `ui.ptOpen = true` puis `render()`.
- **Projet de l'élève** : `renderPjProf` est devenu `pjProfHtml()` (deux sections), insérées dans `renderCarnetCfg` avant « Carnets reçus ».
  - `renderPjProf()` affiche désormais le carnet. `go('projet','eleve')` mène à `carnetcfg/carnet`.
  - L'onglet est retiré de `SECT.u3`, `SECT.projet`, `SECT.s1` et `UNI_REF.contrats`. Libellé : « 📓 Carnet & projet de l'élève ».
- **Question ouverte** (à la date du 9 décembre) : fusionner « Pilotage & attendus » et « Contrats des élèves » ? Une proposition a été faite à l'utilisatrice ; elle n'est pas engagée.

## Outils

- `/home/claude/tools/lot84.py` : patch de l'incrément A, appliqué sur le `index.html` de 8.0.2.
- `/home/claude/tools/lot85.py` : patch PED-01, appliqué sur le `index.html` de 8.1.0-alpha.
- `/home/claude/tools/lot86.py` : patch PED-02, appliqué sur le `index.html` de 8.2.0-alpha.
- `/home/claude/tools/lot87.py` : patch PED-03, appliqué sur le `index.html` de 8.3.0-alpha.
- Scripts de test dans `TESTS.zip` : `crawl2.py`, `tnav84.py`, `parcours.py`, `perf84.py`, `t84.py`, `t810sw.py`, R01.

## Prochaines étapes proposées

En attente d'accord, dans cet ordre :

1. Retour de l'utilisatrice sur l'incrément A.
2. ~~PED-01~~ fait en 8.2.0-alpha.
3. ~~PED-02~~ fait en 8.3.0-alpha.
4. ~~PED-03~~ fait en 8.4.0-alpha. **PED-05 Fiche élève, PED-06 Échanges.** Champs QR optionnels ; `v` inchangé.
5. **UX-04 Bibliothèque** et **UX-05 Graphisme**.


## 8.5.0-alpha · 9 décembre 2026 · séquence, échauffement, présence

Demande de l'enseignante : séance ouverte sur plusieurs jours, contenus et piliers paramétrables, lancement de la leçon du jour, fiches qui se ferment, absents et inaptes, type balise, retrait des exemples, menu Échauffement, fusion des écrans de contrats.

Patchs reproductibles (dans `tests/`), appliqués dans l'ordre sur l'index.html de la 8.4.2-alpha :
- `lot90.py` Séquence : `seanceDay`, `seanceWin`, `seanceAvant`, `seanceApres`, `seanceOpen`, `dayKey`, `CYW` (fenêtre `cy.win`, 3/3 par défaut), `qrLesson`. Le QR de séance porte `ld` et `win` (champs facultatifs : les anciennes tablettes les ignorent). Les saisies de leçon (carnet, projets, observations, auto-évaluation, QR des saisies) passent de `todayKey()` à `dayKey()`. Les données personnelles, les exports et les noms de fichiers restent sur la vraie date. Ajouts : `progContentsHtml` (PG_CATS), `progPilHtml`, visionneuse `pdfView` (dans `download` pour un Blob .pdf).
- `lot91.py` Courses : `isBal` (champ `c.bal`, repli sur `balT > 0` ou `ar`), `balOn = isBal`, bouton de type « bal ». Les exemples de course et `gameModelsPanel` sont retirés de l'écran (les fonctions restent). Si aucun modèle n'existe, la course du bac est proposée.
- `lot92.py` Présence : `s.stat` (abs/inap), `s.resp` (clés d'équipe), `setStat` (mémorise et restaure `runs`), `presenceHtml`, `respCell`, `cls.pr` dans le QR, `CN().inap` (cases du carnet inapte, transmises avec `cn`), `cnInapHtml`, données `cnStu(sid).i`.
- `lot93.py` Échauffement : `S.settings.warm` {mode, imp, pick, list, ex}, `WU_SUGG`, `renderWarmProf`, `wuPacket` → `set.wu` → `S.settings.wuEl`, `cnWarmHtml`, choix `cnStu(sid).w`. Catégorie `warm:<id>` dans la Séquence.
- `lot94.py` Contrats : `renderPilotage` affiche l'écran fusionné (`renderPilotageCore` + `renderVmaCore` sans en-tête), `renderVma` y renvoie pour l'enseignant. Un onglet unique « contrats » ; « pilotage » y est redirigé.
- `lot95.py` Numéro de version.

Tests : `t90` à `t94` (nouvelles fonctions, vrais clics, horloge décalée côté élève), `t850sw` (mise à jour depuis 8.4.2), suites existantes relancées et comparées à la 8.4.2 : voir `RAPPORT-TESTS-8.5.0-alpha.md`.

Prochaines étapes proposées :
1. Retour de l'enseignante sur la 8.5.0-alpha, puis test sur l'iPad mini 2 (fenêtre de séance, visionneuse PDF, carnet de l'inapte).
2. Fiches PDF : ajouter l'échauffement et la présence (absents, inaptes, responsables).
3. PED-05 Fiche élève, PED-06 Échanges (dont temps de passage saisis sur tablette).


## 8.5.1-alpha · 9 décembre 2026 · VAL-01

- `lot96.py` : vue `diag` (permise sur tablette élève), `valRun` (vérifications automatiques sur paquet fictif : `encodePacket` → `chunkQR` → `qrDataURL` → `decodeImageSource` → `decodePacket`), `valPdf`, `VAL_MAN` (16 contrôles), `valReport`. Réponses dans `localStorage["demifond-val01"]`, à part des données de la classe.
- `lot97.py` : numéro de version.
- Protocole : `docs/PROTOCOLE-VAL-01.md`. Les rapports reçus des iPad décideront des corrections de la 8.5.2.


## 8.5.2-alpha · 9 décembre 2026 · illustrations v8.5

- Source : demi-fond-illustrations-v8.5.zip (33 images fournies par l'enseignante, au double de la taille d'affichage). Contrôle image par image : aucun texte lisible ni logo de marque. Deux retouches locales (OpenCV, copie de zones voisines) : la silhouette d'animal dans `bal-balise`, les fausses lettres en haut du tableau de `seq-sequence`.
- Conversion : recadrage centré au rapport cible, réduction Lanczos, JPEG qualité 82 progressif et WebP qualité 80. Les noms et dimensions des images remplacées sont inchangés. Nouvelles images en 640 × 420.
- `lot98.py` : `bandIllu()` (bandeau de 170 px, 140 px sur téléphone, 120 px dans la Présence). Les panneaux sont en grille : pas d'image flottante. Bandeaux dans renderWarmProf, cnWarmHtml, renderProg, presenceHtml, cnInapHtml, arOptsHtml (type balise) et renderPilotageCore. Textes de description (alt) mis à jour.
- `lot99.py` : version, `sw.js` (6 nouvelles images WebP en précache).
- Point d'attention iPad mini 2 : sous iOS 12, l'application affiche les JPEG, qui ne sont pas préchargés. Ils sont mis en cache au premier affichage avec Internet. À vérifier pendant VAL-01 (contrôle m2, mode avion) ; si besoin, préchargement des JPEG dans la 8.5.3.


## 8.5.3-alpha · 9 décembre 2026 · illustrations « jeu vidéo »

- Revue des 56 illustrations : 19 dans le style « jeu vidéo » (pack gaming v2), 33 en dessin animé 3D (v8.5), 4 en BD. Planche de référence et prompt fournis à l'enseignante.
- Demi-fond_33_illustrations_1.zip : 28 images retenues. 5 écartées pour visages déformés ou image floue.
- Demi-fond_9_corrections.zip : 8 images retenues. r-famille écartée (têtes coupées).
- Deux images fournies ensuite : la piste avec les élèves (eps-piste, recadrée en 4:3, coin gauche à x = 170, l'élève en fauteuil reste visible) et la famille sur trois générations (r-famille, bandeau 720 × 210, haut du recadrage à y = 55 pour garder toutes les têtes).
- `delogo85.py` et `delogo86.py` : 30 logos effacés au total (zones listées sur les vêtements et chaussures, reconstruction OpenCV), contrôle avant/après. Conversion inchangée (dimensions d'origine, JPEG 82 / WebP 80).
- `lot100.py` : textes de description (outils ×2, perso-parc ×2, r-recup, r-famille), version, cache. eps-piste garde sa description d'origine (élèves en cours d'EPS sur la piste).
- Tests : `t853sw.py` (mise à jour 8.5.2 → 8.5.3, données conservées, hors connexion OK) ; `shots92.py` (aucune image manquante, 0 erreur JS) ; `smoke.py` (79 écrans × 4 formats, 0 problème) ; `t84` identique.


## 8.6.0-alpha · 9 décembre 2026 · accueil « Sport gaming », contrats dans « Je prépare »

- Cahier des charges de l'enseignante : refonte graphique et ergonomique de l'accueil, sans changement de fonctionnement.
- `lot101.py` :
  - `renderHomeEleve` reprend le même contenu avec de nouvelles classes `.gx-*` : mêmes `data-action`, mêmes intitulés, mêmes images. Les accroches `bd2-bubble` et `bd2-sign` sont retirées.
  - Styles isolés sous `.gx` (les anciennes règles `.bd2` restent, inutilisées).
  - Grille : 1 colonne sous 560 px ; 2 colonnes de 560 à 759 px ; à partir de 760 px, « En EPS » sur deux rangées et les deux autres tuiles à droite.
  - `clamp()` est précédé d'une valeur fixe pour iOS 12. Le contraste renforcé (`body.hc`) est géré.
  - Auteurs : signature, À propos (avec le crédit historique de Romain CHAUVIRE), pied des PDF, métadonnée /Author.
- `lot102.py` : `SECT.u2` gagne l'onglet `projet/contrats` ; `uniOf` et `sectOf` rattachent `projet` à « Je prépare » ; `UNI_REF.contrats` est retiré et la carte ajoutée à `UNI_REF.prepare` ; `renderUni('contrats')` mène à « Je prépare ».
- `lot103.py` : version, auteurs dans `sw.js`, `manifest.webmanifest` et README.
- Tests : voir `RAPPORT-TESTS-8.6.0-alpha.md`.
