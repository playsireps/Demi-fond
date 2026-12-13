# Rapport de tests · 8.11.0-alpha (13 décembre 2026)

Données fictives uniquement. Chrome sans interface (Playwright). iPad mini 2 / iOS 12.5.7 non testé sur l'appareil : relecture du code seulement.

| Test | Résultat |
|---|---|
| t150 (tablette 1280×900 et téléphone 390×844) : Accueil « 🏫 Ma classe » avec gestion des classes ; Élèves en 7 lignes, classe en grand sans pastilles, détail déplié sur place, « Faire l'appel » amène le tableau sous la barre du haut ; leçon et réglages sans onglets, « ← Retour à la leçon » ; Carnet en 5 lignes, chaque « Régler » amène sa partie sous la barre du haut ; Chrono avec la classe en grand ; « Changer de classe » ramène à l'Accueil ; pas de débordement | conforme, 0 erreur |
| t108c, t120d, t130d : anciens tests adaptés (classe démo et copie des réglages à l'Accueil, détail des options dans le cockpit) | conformes |
| Parcours 82 écrans × 4 formats | 0 problème, 0 erreur JS |
| Autres régressions (t84c à t148, t104 sans doublon) | 0 erreur |
| Mise à jour du service worker (cache demi-fond-v8110a), hors connexion | conforme |
