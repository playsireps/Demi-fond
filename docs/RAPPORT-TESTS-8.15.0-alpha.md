# Rapport de tests · 8.15.0-alpha (15 décembre 2026)

Données fictives (classe exemple). Chrome sans interface (Playwright). iPad mini 2 non testé sur l'appareil.

| Test | Résultat |
|---|---|
| t173 (tablette 1024×768, téléphone 390×844) : une colonne figée « Léo A. » (91 px, reste en place après défilement de 600 px) ; Appel fait → colonne « Appel ✔ » de 105 px (✓🏃) ; Régler VMA → Élève, Appel, VMA + bandeau ; Attendus → + Forme ; Groupes → Équipe + réglage déplié ; Tout afficher ; Modifier l'appel ; relecture → Nom, Prénom ; élève ajouté → noms saisissables ; pas de débordement | conforme, 0 erreur |
| t143b, t150b : anciens tests adaptés (colonnes figées en relecture, « Faire l'appel ») | conformes |
| Parcours 83 écrans × 4 formats | 0 problème, 0 erreur JS |
| Autres régressions | 0 erreur |
| Mise à jour du service worker (demi-fond-v8150a), hors connexion | conforme |
