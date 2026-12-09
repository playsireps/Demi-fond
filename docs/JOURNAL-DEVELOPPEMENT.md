# Journal de développement · RunNEPS Essentiel / Demi-fond CA1

Ce journal permet de reprendre le travail dans une nouvelle conversation.

## État au 9 décembre 2026

- **Publié** sur playsireps/Demi-fond :
  - 8.0.1 : correctif R01 ;
  - 8.0.2 : illustrations Gaming Performance v2, logos retouchés, service worker en `cache: "reload"`.
- **Publié** le 9 décembre : 8.1.0-alpha, incrément A de la refonte enseignant (commit d68942f).
- **Livré, non publié** : 8.2.0-alpha, PED-01 Contrats, autorisé par l'utilisatrice le 9 décembre (« Ok commence »).
- **Livré, non publié** : 8.3.0-alpha, PED-02 Chronométrage, autorisé le 9 décembre (« Ok pour ped-02 »).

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

## Outils

- `/home/claude/tools/lot84.py` : patch de l'incrément A, appliqué sur le `index.html` de 8.0.2.
- `/home/claude/tools/lot85.py` : patch PED-01, appliqué sur le `index.html` de 8.1.0-alpha.
- `/home/claude/tools/lot86.py` : patch PED-02, appliqué sur le `index.html` de 8.2.0-alpha.
- Scripts de test dans `TESTS.zip` : `crawl2.py`, `tnav84.py`, `parcours.py`, `perf84.py`, `t84.py`, `t810sw.py`, R01.

## Prochaines étapes proposées

En attente d'accord, dans cet ordre :

1. Retour de l'utilisatrice sur l'incrément A.
2. ~~PED-01~~ fait en 8.2.0-alpha.
3. ~~PED-02~~ fait en 8.3.0-alpha.
4. **PED-03 Régularité, PED-05 Fiche élève, PED-06 Échanges.** Champs QR optionnels ; `v` inchangé.
5. **UX-04 Bibliothèque** et **UX-05 Graphisme**.
