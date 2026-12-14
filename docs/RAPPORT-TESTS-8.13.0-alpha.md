# Rapport de tests · 8.13.0-alpha (14 décembre 2026)

Données fictives uniquement. Chrome sans interface (Playwright). iPad mini 2 / iOS 12.5.7 non testé sur l'appareil : relecture du code seulement (pas de syntaxe récente ajoutée ; marges au lieu de « gap » flex pour la barre du haut).

| Test | Résultat |
|---|---|
| t161 (tablette, téléphone) : accueil sans onglets ni lignes de validation ; « Aucune leçon datée » avec « Préparer la leçon » ; avec leçon et VMA « ✔ Tout est prêt » ; onglets espacés de 8 px ; version et auteurs visibles (fixes) à l'accueil, masqués ailleurs ; viewport sans zoom | conforme |
| Pavé du code (768×1024, 1024×768, 390×844, 1280×900, page défilée) | centré (écart ≤ 0,5 px) |
| t162 (tablette, téléphone) : en-tête élève sans « Mon carnet » ; réglages sans « Ma tablette » ; « Ce que j'apprends » absent sans piliers, présent avec ; Je me prépare : « À remplir par toi », présentation masquée avant validation, validation → relecture (champs verrouillés) + envoi + présentation ; Modifier ; tout imposé → écran complété ; Je m'entraîne seul : série 0:04 → récupération 0:02 → série suivante, distance notée ; absent si courses imposées ; Je cours : FC ; Après : bilan | conforme, 0 erreur |
| fr162 : écrans élèves nouveaux en anglais | plus de français (hors prénoms et noms d'exercices saisis) |
| Parcours 83 écrans × 4 formats | 0 problème, 0 erreur JS |
| Régressions (t84c à t158, t104 sans doublon) ; t130e, t135b, t138b adaptés aux éléments retirés | 0 erreur |
| Mise à jour du service worker (demi-fond-v8130a), hors connexion | conforme |

Non vérifiable ici : blocage du zoom et sons sur iPad réel.
