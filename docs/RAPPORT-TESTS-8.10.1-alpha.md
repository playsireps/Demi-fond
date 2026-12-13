# Rapport de tests · 8.10.1-alpha (12 décembre 2026)

Données fictives uniquement. Chrome sans interface (Playwright). iPad mini 2 / iOS 12.5.7 non testé sur l'appareil : relecture du code seulement (aucune syntaxe récente ajoutée).

| Test | Résultat |
|---|---|
| t148 (tablette 1280×900 et téléphone 390×844) : tuile « 🔥 Échauffement · 6:00 », écran exercice 1/4, décompte après 2 s (1:30 → 1:28), suivant, précédent, bascule automatique vers l'exercice 2, fin « ✔ Échauffement terminé » avec lien vers Course 1, retour à la course, mode au choix (durée totale), lien depuis le programme, pas de débordement horizontal | conforme |
| Données de course avant/après l'échauffement | identiques |
| Parcours 82 écrans × 4 formats | 0 problème, 0 erreur JS |
| Régressions (t84c à t143, t104 sans doublon) | 0 erreur |
| Mise à jour du service worker (cache demi-fond-v8101a), hors connexion | conforme |

Les bips n'ont pas été écoutés : le navigateur de test n'a pas de sortie son.
