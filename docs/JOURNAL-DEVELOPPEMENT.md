# Journal de développement · RunNEPS Essentiel / Demi-fond CA1

Ce journal permet de reprendre le travail dans une nouvelle conversation.

## État au 9 décembre 2026

- **Publié** sur playsireps/Demi-fond :
  - 8.0.1 : correctif R01 ;
  - 8.0.2 : illustrations Gaming Performance v2, logos retouchés, service worker en `cache: "reload"`.
- **Livré, non publié** : 8.1.0-alpha, incrément A de la refonte enseignant.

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

## Outils

- `/home/claude/tools/lot84.py` : patch de l'incrément A, appliqué sur le `index.html` de 8.0.2.
- Scripts de test dans `TESTS.zip` : `crawl2.py`, `tnav84.py`, `parcours.py`, `perf84.py`, `t84.py`, `t810sw.py`, R01.

## Prochaines étapes proposées

En attente d'accord, dans cet ordre :

1. Retour de l'utilisatrice sur l'incrément A.
2. **PED-01 Contrats.** Attendu, projet et contrat validé, stockés en structures parallèles, sans réécrire `race().targets`. Hiérarchie : classe < groupe < élève, la plus précise l'emportant. Fourchettes et 3 écarts.
3. **PED-02 Journal de passages.** `race().ev[sid]`, horodaté sur le temps individuel (offset), avec annulation traçable.
4. **PED-03 Régularité, PED-05 Fiche élève, PED-06 Échanges.** Champs QR optionnels ; `v` inchangé.
5. **UX-04 Bibliothèque** et **UX-05 Graphisme**.
