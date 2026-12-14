# Rapport de tests · 8.14.0-alpha (14 décembre 2026)

Données fictives uniquement. Chrome sans interface (Playwright). iPad mini 2 / iOS 12.5.7 non testé sur l'appareil : relecture du code seulement.

| Test | Résultat |
|---|---|
| t167 (tablette 1024×768, téléphone 390×844) : carte de la leçon avec 4 contenus + 4 réglages, aucun cadre séparé ; « Régler » Course 2 → Courses & séries sur Course 2 ; « Régler » Test VMA → demi-Cooper ; Chrono hors Animer : barre des courses, bouton Animer, panneau Leçon du jour, pas de tuiles de classe, 1 tuile d'exemple, choix d'un autre élève ; Démarrer → mode Animer, course en cours, 20 tuiles, barre des courses dans le bandeau ; téléphone : chronomètre 118 px, bandeau 28 px, tuiles 499 px, outils masqués puis affichés, bandeau dépliable ; pause puis sortie d'Animer : tuiles conservées ; pas de débordement | conforme, 0 erreur |
| t120e, t141e (tuiles balise) : passent en mode Animer | conformes |
| Parcours 83 écrans × 4 formats | 0 problème, 0 erreur JS |
| Autres régressions | 0 erreur |
| Mise à jour du service worker (demi-fond-v8140a), hors connexion | conforme |
