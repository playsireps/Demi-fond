# Feuille de route actualisée

La feuille de route officielle R01–R33 n'a pas été fournie. Elle n'est **pas renumérotée** ici. Les chantiers ci-dessous sont des **propositions de travail** (identifiants UX, PED et VAL du prompt). Leur rattachement aux micro-phases R reste à faire avec l'utilisatrice.

## Micro-phases officielles connues

| Micro-phase | Statut dans la ligne Demi-fond 8.x |
|---|---|
| R01 · collision `withCourse` | **Corrigée** en 8.0.1 (fonction unique), testée fonctionnellement : calcul et archivage multi-courses, non-régression, mise à jour |
| R02 à R33 | Inconnues ici, **aucune commencée** |

## Chantiers proposés (nouveaux)

| Chantier | Statut | Version | Modifie les données ? | Rattachement R |
|---|---|---|---|---|
| UX-01 Inventaire | ✅ fait | audit du 8 décembre | non | à définir |
| UX-02 Reclassement | ✅ fait (incrément A) | 8.1.0-alpha | non | à définir |
| UX-03 Navigation | ✅ fait (incrément A) | 8.1.0-alpha | non | à définir |
| PED-04 Cockpit | ✅ partiel : indicateurs existants seulement | 8.1.0-alpha | non | à définir |
| PED-01 Contrats | ✅ fait (accord du 9 décembre) | 8.2.0-alpha | oui (ajouts : att, cv, pinit, ctTol, ct en QR et en historique) | à rattacher (probablement R02+) |
| PED-02 Chronométrage des passages | ✅ fait (accord du 9 décembre) | 8.3.0-alpha | oui (ajouts : race.ev, evRun, cmode, psg archivé) | à rattacher |
| PED-03 Régularité | ✅ fait (accord du 9 décembre) | 8.4.0-alpha | non (réglages reg et stratégie attendue facultative ; rg archivé) | à rattacher |
| PED-05 Fiche individuelle | ⏸ | — | non | idem |
| PED-06 Échanges | ⏸ | — | oui (champs QR optionnels) | idem |
| UX-04 Bibliothèque | ⏸ | — | léger | idem |
| UX-05 Graphisme | ⏸ (après validation fonctionnelle) | — | non | idem |
| VAL-01 Validation | en continu | — | non | transversal |
